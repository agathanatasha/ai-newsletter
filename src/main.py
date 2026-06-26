from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from datetime import datetime, timedelta
from datetime import timezone as dt_timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional
from urllib.parse import urljoin, urlparse

try:
    from .tracing import build_tracer, usage_details_from_response
except ImportError:  # pragma: no cover - supports `python src/main.py`
    from tracing import build_tracer, usage_details_from_response

feedparser = None  # type: ignore[assignment]
requests = None  # type: ignore[assignment]
trafilatura = None  # type: ignore[assignment]
yaml = None  # type: ignore[assignment]
BeautifulSoup = None  # type: ignore[assignment]
dateparser = None  # type: ignore[assignment]
gettz = None  # type: ignore[assignment]
completion = None  # type: ignore[assignment]


@dataclass(frozen=True)
class Source:
    id: str
    name: str
    type: str
    enabled: bool
    watchlist: bool = False
    feed_url: Optional[str] = None
    homepage_url: Optional[str] = None


def _end_of_day(date_str: str, tz_name: str) -> Optional[datetime]:
    """
    Interpret YYYY-MM-DD as the end of that day in the configured timezone.
    """
    try:
        tz = gettz(tz_name)
        if tz is None:
            return None
        d = datetime.strptime(date_str.strip(), "%Y-%m-%d")
        return datetime(d.year, d.month, d.day, 23, 59, 59, 999999, tzinfo=tz)
    except Exception:
        return None


def _require_deps() -> None:
    """
    Import optional runtime deps with a friendlier error than a raw ImportError.
    This repo doesn't pin a single global virtualenv, so running this script without
    installing `ai_newsletter/requirements.txt` is common.
    """
    global \
        feedparser, \
        requests, \
        trafilatura, \
        yaml, \
        BeautifulSoup, \
        dateparser, \
        gettz, \
        completion
    try:
        # LiteLLM has a known Python 3.13 compatibility issue in its *logging*
        # payload generation, where it may emit:
        #   "Error creating standard logging object - __annotations__"
        # This is noisy but non-fatal (your run can still succeed). We filter
        # only that specific message so real errors still surface.
        import logging as _logging
        import warnings as _warnings

        class _LiteLLMNoiseFilter(_logging.Filter):
            def filter(self, record: _logging.LogRecord) -> bool:
                try:
                    msg = record.getMessage()
                except Exception:
                    return True
                if (
                    "Error creating standard logging object" in msg
                    and "__annotations__" in msg
                ):
                    return False
                return True

        for _name in ("LiteLLM", "litellm"):
            _logging.getLogger(_name).addFilter(_LiteLLMNoiseFilter())

        # LiteLLM/openai can trigger noisy but harmless Pydantic v2 serialization warnings
        # like:
        #   "Pydantic serializer warnings: PydanticSerializationUnexpectedValue(...)"
        # Suppress just this warning block (leave other warnings intact).
        _warnings.filterwarnings(
            "ignore",
            message=r"^Pydantic serializer warnings:.*",
            category=UserWarning,
            module=r"pydantic\..*",
        )

        import feedparser as _feedparser
        import requests as _requests
        import trafilatura as _trafilatura
        import yaml as _yaml
        from bs4 import BeautifulSoup as _BeautifulSoup
        from dateutil import parser as _dateparser
        from dateutil.tz import gettz as _gettz
        from dotenv import load_dotenv as _load_dotenv
        from litellm import completion as _completion

        _ = _load_dotenv
        feedparser = _feedparser
        requests = _requests
        trafilatura = _trafilatura
        yaml = _yaml
        BeautifulSoup = _BeautifulSoup
        dateparser = _dateparser
        gettz = _gettz
        completion = _completion
    except ModuleNotFoundError as e:
        print(
            "Missing Python dependency for ai_newsletter.\n\n"
            "Fix:\n"
            "  uv venv\n"
            "  source .venv/bin/activate\n"
            "  uv pip install -r ai_newsletter/src/requirements.txt\n\n"
            f"Missing module: {e.name}",
            file=sys.stderr,
        )
        sys.exit(1)


def _load_local_env(env_path: Path) -> bool:
    """
    Load the local .env file for local runs without overriding shell exports.
    """
    from dotenv import load_dotenv

    return bool(
        load_dotenv(dotenv_path=env_path.expanduser().resolve(), override=False)
    )


def _log_progress(message: str) -> None:
    print(message, file=sys.stderr, flush=True)


def _read_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def _now(tz_name: str) -> datetime:
    tz = gettz(tz_name)
    if tz is None:
        raise ValueError(f"Unknown timezone: {tz_name}")
    return datetime.now(tz=tz)


def _parse_dt(dt_str: str, tz_name: str) -> Optional[datetime]:
    try:
        dt = dateparser.parse(dt_str)
        if dt is None:
            return None
        tz = gettz(tz_name)
        if tz is None:
            return dt
        if dt.tzinfo is None:
            return dt.replace(tzinfo=tz)
        return dt.astimezone(tz)
    except Exception:
        return None


def _dt_from_feedparser_struct_time(st: Any, tz_name: str) -> Optional[datetime]:
    """
    Convert feedparser's *_parsed (time.struct_time) to a tz-aware datetime.
    We treat struct_time values as UTC (typical feedparser behavior) and convert
    to the configured timezone for consistent comparisons.
    """
    if not st:
        return None
    try:
        # struct_time supports indexing; first 6 are Y/M/D/H/M/S.
        dt = datetime(
            int(st[0]),
            int(st[1]),
            int(st[2]),
            int(st[3]),
            int(st[4]),
            int(st[5]),
            tzinfo=dt_timezone.utc,
        )
        tz = gettz(tz_name)
        return dt if tz is None else dt.astimezone(tz)
    except Exception:
        return None


def _published_dt_from_rss_entry(entry: Any, tz_name: str) -> Optional[datetime]:
    """
    Best-effort publish datetime extraction from a feedparser entry.

    Important: if we cannot determine a publish/update timestamp, return None
    so callers can skip the item (prevents older content leaking into a
    "last N hours" digest).
    """
    # Prefer parsed structs when available (more reliable than string parsing).
    for attr in ("published_parsed", "updated_parsed", "created_parsed"):
        dt = _dt_from_feedparser_struct_time(getattr(entry, attr, None), tz_name)
        if dt is not None:
            return dt

    # Fall back to string fields.
    for attr in ("published", "updated", "created"):
        raw = getattr(entry, attr, None)
        if raw:
            dt = _parse_dt(str(raw), tz_name)
            if dt is not None:
                return dt

    return None


def _fetch_url(url: str, timeout_s: int = 20) -> Optional[str]:
    try:
        resp = requests.get(
            url,
            timeout=timeout_s,
            headers={
                "User-Agent": "ai_newsletter/1.0 (personal use; cron digest)",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            },
        )
        resp.raise_for_status()
        return resp.text
    except Exception:
        return None


def _extract_article_text(url: str) -> Optional[str]:
    try:
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            return None
        text = trafilatura.extract(
            downloaded,
            include_comments=False,
            include_tables=False,
            include_links=False,
            favor_recall=False,
        )
        if not text:
            return None
        return text.strip()
    except Exception:
        return None


def _download_trafilatura(url: str) -> Optional[str]:
    try:
        return trafilatura.fetch_url(url)
    except Exception:
        return None


def _extract_article_text_from_downloaded(downloaded: str) -> Optional[str]:
    try:
        if not downloaded:
            return None
        text = trafilatura.extract(
            downloaded,
            include_comments=False,
            include_tables=False,
            include_links=False,
            favor_recall=False,
        )
        if not text:
            return None
        return text.strip()
    except Exception:
        return None


def _extract_published_dt_from_downloaded(
    *, downloaded: str, url: str, tz_name: str
) -> Optional[datetime]:
    """
    Best-effort publish date extraction for HTML pages.

    We try multiple trafilatura APIs because the exact import path/signature can vary.
    If we cannot determine a publish date, return None.
    """
    if not downloaded:
        return None

    meta: Any = None
    try:
        if hasattr(trafilatura, "extract_metadata"):
            try:
                meta = trafilatura.extract_metadata(downloaded, url=url)
            except TypeError:
                meta = trafilatura.extract_metadata(downloaded)
    except Exception:
        meta = None

    if meta is None:
        try:
            from trafilatura.metadata import (
                extract_metadata as _extract_metadata,  # type: ignore
            )

            try:
                meta = _extract_metadata(downloaded, url=url)
            except TypeError:
                meta = _extract_metadata(downloaded)
        except Exception:
            meta = None

    if meta is None:
        return None

    date_val = (
        getattr(meta, "date", None)
        or getattr(meta, "date_published", None)
        or getattr(meta, "published", None)
    )

    if isinstance(date_val, datetime):
        dt = date_val
        tz = gettz(tz_name)
        if tz is None:
            return dt
        if dt.tzinfo is None:
            return dt.replace(tzinfo=tz)
        return dt.astimezone(tz)

    if date_val:
        return _parse_dt(str(date_val), tz_name)

    return None


def _dedupe_keep_order(items: Iterable[dict], key: str) -> List[dict]:
    seen = set()
    out: List[dict] = []
    for it in items:
        k = it.get(key)
        if not k or k in seen:
            continue
        seen.add(k)
        out.append(it)
    return out


def _load_sources(sources_yaml: Path) -> List[Source]:
    raw = _read_yaml(sources_yaml)
    sources = []
    for s in raw.get("sources", []):
        sources.append(
            Source(
                id=str(s.get("id", "")).strip(),
                name=str(s.get("name", "")).strip(),
                type=str(s.get("type", "")).strip(),
                enabled=bool(s.get("enabled", True)),
                watchlist=bool(s.get("watchlist", False)),
                feed_url=(
                    str(s.get("feed_url")).strip() if s.get("feed_url") else None
                ),
                homepage_url=(
                    str(s.get("homepage_url")).strip()
                    if s.get("homepage_url")
                    else None
                ),
            )
        )
    return [s for s in sources if s.id and s.name and s.type]


def _load_sources_inline(raw_sources: Any) -> List[Source]:
    """
    Accept a list of dicts with the same shape as `sources.yaml` and return Source objects.
    """
    if not isinstance(raw_sources, list):
        return []
    sources: List[Source] = []
    for s in raw_sources:
        if not isinstance(s, dict):
            continue
        sources.append(
            Source(
                id=str(s.get("id", "")).strip(),
                name=str(s.get("name", "")).strip(),
                type=str(s.get("type", "")).strip(),
                enabled=bool(s.get("enabled", True)),
                watchlist=bool(s.get("watchlist", False)),
                feed_url=(
                    str(s.get("feed_url")).strip() if s.get("feed_url") else None
                ),
                homepage_url=(
                    str(s.get("homepage_url")).strip()
                    if s.get("homepage_url")
                    else None
                ),
            )
        )
    return [s for s in sources if s.id and s.name and s.type]


def _dedupe_str_keep_order(items: List[str]) -> List[str]:
    out: List[str] = []
    seen: set[str] = set()
    for s in items:
        s = (s or "").strip()
        if not s or s in seen:
            continue
        seen.add(s)
        out.append(s)
    return out


def _get_cfg_bool(cfg: dict, path: List[str], default: bool = False) -> bool:
    cur: Any = cfg
    for p in path:
        if not isinstance(cur, dict):
            return default
        cur = cur.get(p)
    return bool(default if cur is None else cur)


def _get_cfg_int(cfg: dict, path: List[str], default: int) -> int:
    cur: Any = cfg
    for p in path:
        if not isinstance(cur, dict):
            return default
        cur = cur.get(p)
    try:
        return int(cur)
    except Exception:
        return default


def _get_cfg_list_str(
    cfg: dict, path: List[str], default: Optional[List[str]] = None
) -> List[str]:
    cur: Any = cfg
    for p in path:
        if not isinstance(cur, dict):
            return list(default or [])
        cur = cur.get(p)
    if cur is None:
        return list(default or [])
    if isinstance(cur, list):
        out = []
        for v in cur:
            s = str(v).strip()
            if s:
                out.append(s)
        return out
    # Allow a single string
    s = str(cur).strip()
    return [s] if s else list(default or [])


def _iter_hackernews_discovery(
    *,
    keywords: List[str],
    tz_name: str,
    since_dt: datetime,
    until_dt: datetime,
    max_items_per_keyword: int,
) -> Iterable[Dict[str, Any]]:
    """
    Pull recent HN stories via Algolia API for each keyword.
    Produces "article-like" dicts compatible with the rest of the pipeline.
    """
    if not keywords:
        return []

    since_ts = int(since_dt.timestamp())
    until_ts = int(until_dt.timestamp())
    seen_urls: set[str] = set()
    out: List[Dict[str, Any]] = []

    for kw in keywords:
        kw = (kw or "").strip()
        if not kw:
            continue
        try:
            resp = requests.get(
                "https://hn.algolia.com/api/v1/search_by_date",
                params={
                    "query": kw,
                    "tags": "story",
                    "numericFilters": f"created_at_i>={since_ts},created_at_i<={until_ts}",
                    "hitsPerPage": max_items_per_keyword,
                },
                timeout=15,
                headers={"User-Agent": "ai_newsletter/1.0 (hn-discovery)"},
            )
            resp.raise_for_status()
            data = resp.json() or {}
        except Exception:
            continue

        for hit in data.get("hits", []) or []:
            title = str(hit.get("title") or "").strip()
            hn_id = hit.get("objectID")
            external_url = str(hit.get("url") or "").strip()
            hn_url = f"https://news.ycombinator.com/item?id={hn_id}" if hn_id else ""
            if not hn_url:
                continue
            if hn_url in seen_urls:
                continue
            seen_urls.add(hn_url)

            points = hit.get("points", None)
            comments = hit.get("num_comments", None)
            created_at = str(hit.get("created_at") or "").strip()
            created_at_dt = _parse_dt(created_at, tz_name)
            # Defensive: even though the API is filtered, keep strict local bounds too.
            if created_at_dt is None:
                continue
            if created_at_dt < since_dt or created_at_dt > until_dt:
                continue
            snippet_bits = []
            if isinstance(points, int):
                snippet_bits.append(f"{points} points")
            if isinstance(comments, int):
                snippet_bits.append(f"{comments} comments")
            if snippet_bits:
                meta = " | ".join(snippet_bits)
                content = f"HN ({kw}): {meta}"
            else:
                content = f"HN ({kw})"

            out.append(
                {
                    "source": "Hacker News",
                    "title": title or f"HN story about {kw}",
                    # Always point the primary URL at the HN discussion link.
                    "url": hn_url,
                    # Optional: external article link if the story has one.
                    "external_url": external_url,
                    "published": created_at,
                    "content": content,
                    "watchlist": False,
                    "_raw_type": "hn",
                }
            )

    return out


def _iter_x_rss_discovery(
    *,
    rss_urls: List[str],
    since_dt: datetime,
    until_dt: datetime,
) -> Iterable[Dict[str, Any]]:
    """
    Optional: parse RSS feeds that represent X/Twitter content (e.g. RSSHub/Nitter).
    """
    if not rss_urls:
        return []

    out: List[Dict[str, Any]] = []
    seen_urls: set[str] = set()

    for feed_url in rss_urls:
        feed_url = (feed_url or "").strip()
        if not feed_url:
            continue
        try:
            feed = feedparser.parse(feed_url)
        except Exception:
            continue

        feed_title = str(getattr(feed, "feed", {}).get("title", "") or "").strip()
        source_name = f"X (RSS): {feed_title}" if feed_title else "X (RSS)"

        for entry in getattr(feed, "entries", []) or []:
            url = str(getattr(entry, "link", "") or "").strip()
            if not url or url in seen_urls:
                continue
            published = (
                getattr(entry, "published", None)
                or getattr(entry, "updated", None)
                or ""
            )
            published_dt = _published_dt_from_rss_entry(entry, "UTC")
            # Enforce the time window strictly: if we can't determine the publish
            # time, skip to avoid leaking older content into the digest.
            if published_dt is None:
                continue
            published_local = (
                published_dt.astimezone(since_dt.tzinfo)
                if since_dt.tzinfo is not None and published_dt.tzinfo is not None
                else published_dt
            )
            if published_local < since_dt or published_local > until_dt:
                continue

            title = str(getattr(entry, "title", "") or "").strip()
            summary = str(getattr(entry, "summary", "") or "").strip()

            seen_urls.add(url)
            out.append(
                {
                    "source": source_name,
                    "title": title or "X/Twitter update",
                    "url": url,
                    "published": str(published),
                    "content": summary or title,
                    "watchlist": False,
                    "_raw_type": "x",
                }
            )

    return out


def _iter_rss_articles(
    source: Source, tz_name: str, since_dt: datetime, until_dt: datetime
) -> Iterable[Dict[str, Any]]:
    if not source.feed_url:
        return []

    feed = feedparser.parse(source.feed_url)
    for entry in feed.entries:
        url = getattr(entry, "link", None) or getattr(entry, "id", None)
        title = getattr(entry, "title", None) or ""
        published_dt = _published_dt_from_rss_entry(entry, tz_name)
        # Enforce the time window strictly: if we can't determine the publish
        # time, skip to avoid leaking older content into the digest.
        if published_dt is None:
            continue
        if published_dt < since_dt or published_dt > until_dt:
            continue

        summary = getattr(entry, "summary", None) or ""
        yield {
            "source": source.name,
            "title": title.strip(),
            "url": str(url).strip() if url else "",
            "published": published_dt.isoformat(),
            "content": summary.strip(),
            "watchlist": bool(source.watchlist),
            "_raw_type": "rss",
        }


def _candidate_links_from_homepage(homepage_url: str, max_links: int = 40) -> List[str]:
    html = _fetch_url(homepage_url)
    if not html:
        return []

    base = urlparse(homepage_url)
    homepage_norm = homepage_url.rstrip("/")
    base_path = (base.path or "").rstrip("/")
    soup = BeautifulSoup(html, "html.parser")

    links: List[str] = []
    for a in soup.find_all("a", href=True):
        href = a.get("href", "").strip()
        if not href or href.startswith("#"):
            continue
        abs_url = urljoin(homepage_url, href)
        u = urlparse(abs_url)
        if u.scheme not in ("http", "https"):
            continue
        if u.netloc != base.netloc:
            continue
        # For "homepage crawling" sources, stay under the configured homepage path.
        #
        # Example: if homepage_url is https://www.kubeflow.org/blog/ we should not
        # accidentally ingest https://www.kubeflow.org/ (nav link) as an "article".
        if base_path:
            if not u.path.startswith(base_path + "/"):
                continue
        # Skip the homepage/listing page itself; it's rarely an article and often has
        # "last modified" metadata that can look recent.
        if abs_url.rstrip("/") == homepage_norm:
            continue
        # Skip obvious site roots (extra defense; common in nav bars).
        if u.path in ("", "/"):
            continue
        # Skip obvious non-articles
        if any(
            seg in u.path.lower()
            for seg in ["/tag/", "/tags/", "/category/", "/about", "/privacy"]
        ):
            continue
        links.append(abs_url)
        if len(links) >= max_links:
            break

    # Keep order but dedupe
    out = []
    seen = set()
    for u in links:
        if u in seen:
            continue
        seen.add(u)
        out.append(u)
    return out


def _iter_html_articles(
    source: Source,
    tz_name: str,
    since_dt: datetime,
    until_dt: datetime,
    max_articles: int,
) -> Iterable[Dict[str, Any]]:
    if not source.homepage_url:
        return []

    # Generic fallback: crawl homepage links and try to extract text.
    # We enforce the same `since_dt` time window as RSS by extracting publish
    # dates from HTML metadata. If we can't determine a publish date, we skip the
    # page to avoid leaking older content into a "last N hours" digest.
    for url in _candidate_links_from_homepage(source.homepage_url)[: max_articles * 2]:
        downloaded = _download_trafilatura(url)
        if not downloaded:
            continue
        published_dt = _extract_published_dt_from_downloaded(
            downloaded=downloaded, url=url, tz_name=tz_name
        )
        if published_dt is None or published_dt < since_dt or published_dt > until_dt:
            continue

        text = _extract_article_text_from_downloaded(downloaded)
        if not text:
            continue
        # Title guess: first line from extracted text is often a heading; keep it for LLM.
        title_guess = text.splitlines()[0].strip() if text else ""
        yield {
            "source": source.name,
            "title": title_guess,
            "url": url,
            "published": published_dt.isoformat(),
            "content": text,
            "watchlist": bool(source.watchlist),
            "_raw_type": "html",
        }


def _truncate(s: str, max_chars: int) -> str:
    s = (s or "").strip()
    if len(s) <= max_chars:
        return s
    return s[: max_chars - 200].rstrip() + "\n\n[TRUNCATED]\n"


def _slugify_model_for_filename(model: str) -> str:
    """
    Turn a model id like "gemini/gemini-3-pro-preview" into a filename-safe suffix.
    """
    model = (model or "").strip()
    if not model:
        return "unknown-model"
    # Keep alnum, dot, underscore, dash. Convert slashes/spaces to dashes.
    model = re.sub(r"[\/\s]+", "-", model)
    model = re.sub(r"[^A-Za-z0-9._-]+", "", model)
    model = re.sub(r"-{2,}", "-", model).strip("-")
    return model or "unknown-model"


def _render_prompt(
    prompt_template: str,
    *,
    title: str,
    date_str: str,
    timezone: str,
    since_hours: int,
    articles: List[dict],
) -> str:
    articles_json = json.dumps(articles, ensure_ascii=False, indent=2)
    return (
        prompt_template.replace("{{TITLE}}", title)
        .replace("{{DATE}}", date_str)
        .replace("{{TIMEZONE}}", timezone)
        .replace("{{SINCE_HOURS}}", str(since_hours))
        .replace("{{ARTICLES_JSON}}", articles_json)
    )


def _preflight_model(model: str) -> bool:
    """
    Make a tiny LLM call before expensive source fetching so bad model names or
    credentials fail fast.
    """
    _log_progress(f"Validating model: {model}")
    try:
        completion(
            model=model,
            messages=[
                {"role": "user", "content": "Reply with exactly: ok"},
            ],
            max_tokens=5,
            temperature=1 if model == "openai/gpt-5.5" else 0,
        )
    except Exception as e:
        print(f"ERROR: Model preflight failed for {model!r}: {e}", file=sys.stderr)
        return False
    print(f"Model preflight successful for {model!r}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a daily AI/ML newsletter (Markdown)."
    )
    parser.add_argument(
        "--config",
        default=str(Path(__file__).resolve().parent / "config.yaml"),
        help="Path to config YAML.",
    )
    parser.add_argument(
        "--as-of",
        default="",
        help=(
            "Set the time window end (inclusive). Accepts ISO datetime (e.g. 2025-12-23T08:00:00 "
            "or 2025-12-23T08:00:00-05:00), or a date (YYYY-MM-DD) meaning end-of-day in the configured timezone. "
            "If no timezone offset is provided, the configured timezone is assumed."
        ),
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Do everything except call the LLM and write output (prints prompt size stats).",
    )
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    _load_local_env(script_dir / ".env")
    _require_deps()

    config_path = Path(args.config).expanduser().resolve()
    root_dir = config_path.parent
    cfg = _read_yaml(config_path)

    timezone = str(cfg.get("timezone", "UTC"))
    title_base = (
        str(cfg.get("title", "AI/ML Daily Newsletter")).strip()
        or "AI/ML Daily Newsletter"
    )

    prompt_path = (root_dir / str(cfg.get("prompt_path", "prompt.md"))).resolve()
    sources_path = (root_dir / str(cfg.get("sources_path", "sources.yaml"))).resolve()
    out_dir = (root_dir / str(cfg.get("out_dir", "../newsletter"))).resolve()

    since_hours = int(cfg.get("since_hours", 36))
    max_articles = int(cfg.get("max_articles", 25))
    max_chars_per_article = int(cfg.get("max_chars_per_article", 3500))

    model = str(cfg.get("model", "")).strip()
    if not model and not args.dry_run:
        print(
            "ERROR: No model configured. Set `model:` in ai_newsletter/config.yaml",
            file=sys.stderr,
        )
        return 2

    if model and not args.dry_run and not _preflight_model(model):
        return 2

    now = _now(timezone)

    as_of_dt: Optional[datetime] = None
    raw_as_of = args.as_of.strip()
    if raw_as_of:
        # Support YYYY-MM-DD as a convenience: interpret as end-of-day in configured tz.
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw_as_of):
            as_of_dt = _end_of_day(raw_as_of, timezone)
        else:
            as_of_dt = _parse_dt(raw_as_of, timezone)
        if as_of_dt is None:
            print(
                f"ERROR: Could not parse --as-of value: {args.as_of!r}",
                file=sys.stderr,
            )
            return 2
    else:
        as_of_dt = now

    date_str = as_of_dt.strftime("%Y-%m-%d")
    title = f"{title_base} — {date_str}"

    since_dt = as_of_dt - timedelta(hours=since_hours)
    until_dt = as_of_dt

    prompt_template = prompt_path.read_text(encoding="utf-8")
    sources = _load_sources(sources_path)
    # Allow adding sources directly via config.yaml (no need to edit sources.yaml).
    sources.extend(
        _load_sources_inline(cfg.get("discover", {}).get("additional_sources", []))
    )
    sources = [s for s in sources if s.enabled]

    articles: List[Dict[str, Any]] = []
    for s in sources:
        if s.type == "rss":
            articles.extend(list(_iter_rss_articles(s, timezone, since_dt, until_dt)))
        elif s.type == "html":
            articles.extend(
                list(
                    _iter_html_articles(
                        s, timezone, since_dt, until_dt, max_articles=max_articles
                    )
                )
            )

    # Built-in discovery (HN/X RSS) controlled by config.yaml,
    # so you don't need to enumerate everything in sources.yaml.
    if _get_cfg_bool(cfg, ["discover", "enabled"], default=False):
        keywords = _get_cfg_list_str(cfg, ["discover", "keywords"], default=[])
        keywords.extend(
            _get_cfg_list_str(cfg, ["discover", "additional_relevance"], default=[])
        )
        keywords = _dedupe_str_keep_order(keywords)

        if _get_cfg_bool(cfg, ["discover", "hackernews", "enabled"], default=False):
            hn_max = _get_cfg_int(
                cfg, ["discover", "hackernews", "max_items_per_keyword"], default=3
            )
            articles.extend(
                list(
                    _iter_hackernews_discovery(
                        keywords=keywords,
                        tz_name=timezone,
                        since_dt=since_dt,
                        until_dt=until_dt,
                        max_items_per_keyword=hn_max,
                    )
                )
            )

        if _get_cfg_bool(cfg, ["discover", "x", "enabled"], default=False):
            rss_urls = _get_cfg_list_str(cfg, ["discover", "x", "rss_urls"], default=[])
            articles.extend(
                list(
                    _iter_x_rss_discovery(
                        rss_urls=rss_urls,
                        since_dt=since_dt,
                        until_dt=until_dt,
                    )
                )
            )

    # Clean + dedupe + enrich with extracted text
    articles = _dedupe_keep_order(articles, key="url")

    enriched: List[Dict[str, Any]] = []
    candidate_articles = articles[: max_articles * 2]
    total_candidates = len(candidate_articles)
    for index, a in enumerate(candidate_articles, start=1):
        url = a.get("url", "").strip()
        if not url:
            continue
        raw_type = str(a.get("_raw_type") or "").strip().lower()
        extracted = None
        # For HTML sources we already extracted full text (and paid the fetch cost).
        if raw_type != "html":
            _log_progress(f"Extracting article {index}/{total_candidates}: {url}")
            extracted = _extract_article_text(url)
            if extracted:
                _log_progress(f"Extracted article {index}/{total_candidates}: {url}")
            else:
                _log_progress(
                    f"No extracted text for article {index}/{total_candidates}: {url}"
                )
        else:
            _log_progress(
                f"Using previously fetched HTML article {index}/{total_candidates}: {url}"
            )
        content = extracted or a.get("content", "") or ""
        content = _truncate(content, max_chars=max_chars_per_article)
        enriched.append(
            {
                "source": a.get("source", ""),
                "title": a.get("title", ""),
                "url": url,
                "published": a.get("published", ""),
                "content": content,
                "external_url": a.get("external_url", ""),
                "watchlist": bool(a.get("watchlist", False)),
            }
        )

    enriched = _dedupe_keep_order(enriched, key="url")[:max_articles]

    rendered = _render_prompt(
        prompt_template,
        title=title,
        date_str=date_str,
        timezone=timezone,
        since_hours=since_hours,
        articles=enriched,
    )

    if args.dry_run:
        print(f"Sources enabled: {len(sources)}")
        print(f"Articles collected: {len(enriched)}")
        print(f"Prompt chars: {len(rendered)}")
        return 0

    messages = [
        {
            "role": "system",
            "content": "You write concise, well-cited AI/ML newsletters in Markdown. Follow the user's rules exactly.",
        },
        {"role": "user", "content": rendered},
    ]
    model_suffix = _slugify_model_for_filename(model)
    out_path = out_dir / f"{date_str}-{model_suffix}.md"
    tracer = build_tracer()

    with tracer.generation(
        name="newsletter-generation",
        model=model,
        messages=messages,
        metadata={
            "date": date_str,
            "timezone": timezone,
            "since_hours": since_hours,
            "sources_enabled": len(sources),
            "article_count": len(enriched),
            "prompt_chars": len(rendered),
            "as_of": as_of_dt.isoformat(),
            "output_path": str(out_path),
        },
    ) as generation:
        response = completion(model=model, messages=messages)
        md = response.choices[0].message.content
        if not md or not md.strip():
            generation.update(output=md or "")
            tracer.flush()
            print("ERROR: LLM returned empty content", file=sys.stderr)
            return 3

        update: Dict[str, Any] = {"output": md}
        usage_details = usage_details_from_response(response)
        if usage_details:
            update["usage_details"] = usage_details
        generation.update(**update)
        trace_url = tracer.trace_url()

    generated_at = now.strftime("%H:%M:%S")
    md = f"> Generated: `{generated_at}`\n> Model: `{model}`\n\n{md.strip()}\n"

    out_dir.mkdir(parents=True, exist_ok=True)
    out_path.write_text(md, encoding="utf-8")
    tracer.flush()
    if trace_url:
        print(f"Langfuse trace: {trace_url}")
    print(f"Wrote: {out_path} (model={model})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
