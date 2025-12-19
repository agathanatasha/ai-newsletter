## AI Newsletter (local cron job)

This folder generates a **daily Markdown newsletter** from your chosen sources, using a **remote LLM**. It’s designed so you can:

- Add/remove sources by editing `src/sources.yaml`
- Edit the writing behavior by editing `src/prompt.md`
- Switch models by editing `src/config.yaml` (`model:`)
- Optionally enable built-in discovery (Hacker News + GitHub releases + optional X RSS) via `src/config.yaml` (`discover:`)

## Quickstart

From repo root:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r ai_newsletter/src/requirements.txt

# set credentials for your provider (OpenAI/Anthropic/etc)
export OPENAI_API_KEY='...'

python ai_newsletter/src/main.py --dry-run
python ai_newsletter/src/main.py
```

Output will be written to `newsletter/newsletter-YYYY-MM-DD-<model>.md`.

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

## Discovery (HN + GitHub releases + optional X)

If you don't want to enumerate every site in `src/sources.yaml`, use `src/config.yaml` `discover:`:

- **Hacker News**: keyword search via the HN Algolia API
- **GitHub releases**: Atom feeds for repos you care about (Langfuse, MLflow, Kubeflow, LiteLLM, etc.)
- **X/Twitter (optional)**: supply RSS URLs (from an RSS provider you trust) under `discover.x.rss_urls`

## Cron example

Run every morning at 8am:

```bash
crontab -e
```

Add (adjust paths to your machine and venv):

```bash
0 8 * * * cd /Users/nho/Repositories/test-repo && /Users/nho/Repositories/test-repo/.venv/bin/python ai_newsletter/src/main.py >> ai_newsletter/newsletter/cron.log 2>&1
```


