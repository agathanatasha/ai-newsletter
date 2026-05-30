## AI Newsletter (local cron job)

This folder generates a **daily Markdown newsletter** from your chosen sources, using a **remote LLM**. It’s designed so you can:

- Add/remove sources by editing `src/sources.yaml`
- Edit the writing behavior by editing `src/prompt.md`
- Switch models by editing `src/config.yaml` (`model:`)
- Optionally enable built-in discovery (Hacker News + optional X RSS) via `src/config.yaml` (`discover:`)
- Optionally log newsletter LLM generations to Langfuse when Langfuse credentials are present

## Quickstart

```bash
uv venv
source .venv/bin/activate
uv pip install -r src/requirements.txt

# set credentials for your provider (OpenAI/Anthropic/etc)
export OPENAI_API_KEY='...'

python src/main.py --dry-run
python src/main.py
```

You can also put local credentials in `src/.env`; `src/main.py` always loads that
file directly and keeps any values already exported in your shell.

Normal runs validate the configured model with a tiny LiteLLM request before
fetching sources, so a bad model name or missing provider credential fails fast.
`--dry-run` skips the model call and only checks collection and prompt rendering.

Output will be written to `newsletter/YYYY-MM-DD-<model>.md`.

## Optional Langfuse tracing

Newsletter generation keeps working without Langfuse. To log the LLM generation
trace, install the normal requirements and set your Langfuse project keys in
`src/.env` or export them before running `src/main.py`:

```bash
export LANGFUSE_PUBLIC_KEY='...'
export LANGFUSE_SECRET_KEY='...'

# Optional for self-hosted Langfuse; omit for Langfuse Cloud.
export LANGFUSE_BASE_URL='https://langfuse.example.com'

python src/main.py
```

When configured, each non-dry-run newsletter records one `newsletter-generation`
observation with the model, input messages, generated Markdown, token usage when
LiteLLM returns it, article counts, prompt size, and output path. The script
validates the configured Langfuse credentials when tracing starts and prints the
trace URL after a successful generation.

## Time window (last N hours)

The fetch window is controlled by `src/config.yaml`:

- `since_hours: 36` means the job only includes items published in the **last 36 hours** (relative to `timezone:`).
- RSS/Atom sources are filtered using each entry’s `published/updated` timestamp.
- `type: html` sources (homepage crawling) are filtered by trying to extract a publish date from page metadata; if a publish date can’t be determined, the page is **skipped** to avoid older content leaking into the digest. Prefer RSS when possible.

## Generate a report for a previous date (backfill)

By default, the script uses “now” as the window end. To generate a newsletter for a prior day, set the window end explicitly:

```bash
# Generate the newsletter "as of" end-of-day on 2025-12-23 (in config timezone),
# and write output to newsletter/2025-12-23-<model>.md
python src/main.py --as-of 2025-12-23
```

Or, if you want a specific cutoff time (instead of end-of-day):

```bash
# Treat 2025-12-23 08:00 as the window end (assumes config timezone if no offset is provided)
python src/main.py --as-of "2025-12-23T08:00:00"
```

Notes:
- Backfills work best with **RSS/Atom**. `type: html` sources only crawl the current homepage links, so they may not reliably surface older posts.

## Add a new source

Edit `src/sources.yaml` and append:

```yaml
  - id: some_blog
    name: Some Blog
    type: rss
    feed_url: https://example.com/feed.xml
    homepage_url: https://example.com/
    enabled: true
```

Prefer `type: rss` whenever possible.

## Switching models

Set `model:` in `src/config.yaml` to any LiteLLM-supported model identifier, for example:

- `openai/gpt-4o-mini`
- `anthropic/claude-3-5-sonnet-latest`

Then set the relevant API key(s), e.g. `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`.

## Discovery (HN + optional X)

If you don't want to enumerate every site in `src/sources.yaml`, use `src/config.yaml` `discover:`:

- **Hacker News**: keyword search via the HN Algolia API
- **X/Twitter (optional)**: supply RSS URLs (from an RSS provider you trust) under `discover.x.rss_urls`

For **GitHub releases**, add the repo Atom feeds as normal RSS sources in `src/sources.yaml`, e.g.:

```yaml
  - id: some_project_releases
    name: Some Project (GitHub Releases)
    type: rss
    feed_url: https://github.com/OWNER/REPO/releases.atom
    homepage_url: https://github.com/OWNER/REPO/releases
    enabled: true
    watchlist: true
```

## Cron example

Run every morning at 8am:

```bash
crontab -e
```

Add (adjust paths to your machine):

```bash
0 8 * * * cd /Users/nho/SoftwareEngineeringNotes/ai_newsletter && .venv/bin/python src/main.py >> newsletter/cron.log 2>&1
```


