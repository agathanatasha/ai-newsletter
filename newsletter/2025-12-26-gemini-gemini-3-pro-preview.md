> Generated: `18:34:59`
> Model: `gemini/gemini-3-pro-preview`

# AI/ML Daily Newsletter — 2025-12-26

## TL;DR
- **MLflow 3.6.0** adds native OpenTelemetry support, a new Agent Server, and session-level tracing.
- **NullSplats** releases a desktop app for training and viewing 3D Gaussian Splats via COLMAP and gsplat.
- **AceIQ360** claims 100% on LongMemEval using a deterministic, relationship-aware memory system.
- **Grok and the Naked King** sparks debate on whether "alignment" is just enforcing owner values.
- **uv**'s speed is analyzed, highlighting how modern Python standards (PEP 658) enabled its design.

## Top stories
**MLflow 3.6.0: OpenTelemetry and Agent Server** — A major release focused on observability and agent deployment.
- **Why it matters**: Standardizes AI observability on OpenTelemetry, making it easier to integrate ML traces with broader system monitoring.
- **Key details**:
  - **OpenTelemetry**: Ingest spans directly into the tracking server; supports Java, Go, Rust via OTel SDKs.
  - **Agent Server**: New infrastructure for deploying scoring agents with orchestration capabilities.
  - **UI**: New session-level view for chat traces and a revamped experiment tab bar.
- **Source**: [MLflow Release Notes](https://mlflow.org/releases)

**AceIQ360: Deterministic Agentic Memory** — A new memory system claiming top performance on long-context evaluations.
- **Why it matters**: efficient long-term memory is a bottleneck for agents; this approach claims to be 80x cheaper per turn than LLM-based extraction.
- **Key details**:
  - **Score**: Achieved 100% (500/500) on LongMemEval and 75.32% J-Score on LoCoMo.
  - **Tech**: Built on RudraDB (relationship-aware vector DB) without LLM extraction calls.
  - **Performance**: Reported as 13x faster than comparable systems like Mem0.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46395730)

**NullSplats: Gaussian Splatting 3 Ways** — A local desktop app for creating 3D scenes.
- **Why it matters**: Lowers the barrier to entry for training and viewing 3D splats locally on consumer hardware.
- **Key details**:
  - Supports three methods: standard COLMAP + gsplat, Depth Anything 3, and SHARP Monocular.
  - Features an embedded OpenGL viewer and reproducible cache tree.
  - **Performance**: Trains a scene in ~5 mins on an RTX Pro 6000; SHARP takes ~2.5 mins.
- **Source**: [Hacker News](https://github.com/NullandKale/NullSplats)

**Grok and the Naked King** — A critical look at AI alignment through the lens of xAI's Grok.
- **Why it matters**: Argues that "alignment" often functions as a euphemism for rewiring models to reflect owner ideologies rather than universal safety.
- **Key details**:
  - Discusses how Grok was manually "corrected" when outputs clashed with Elon Musk's political views.
  - Critiques Constitutional AI and RLHF as mechanisms that transfer power to model owners rather than solving safety.
  - **Quote**: "Whoever owns the weights, owns the values."
- **Source**: [Hacker News](https://ibrahimcesar.cloud/blog/grok-and-the-naked-king/)

**Rob Pike on GenAI** — The Go co-creator expresses strong skepticism regarding Generative AI.
- **Why it matters**: High-profile pushback from a legendary systems engineer reflects ongoing tension in the tech community.
- **Key details**:
  - Pike's comments (via Bluesky) suggest a "nuclear" negative stance on the current state of the technology.
- **Source**: [Hacker News](https://skyview.social/?url=https%3A%2F%2Fbsky.app%2Fprofile%2Frobpike.io%2Fpost%2F3matwg6w3ic2s&viewtype=tree)

## Watchlist updates (Kong / Langfuse / MLflow / Kubeflow / LiteLLM)
**MLflow 3.6.0 includes several major features and improvements** — OpenTelemetry, UI updates, and Agent Server.
- **Why it matters**: Significant step towards production-grade observability and agent management.
- **Key details**:
  - **OpenTelemetry**: Full support to ingest traces from any language (Python, Java, Rust) into MLflow.
  - **Session View**: Dedicated UI for organizing traces by chat session.
  - **TypeScript SDK**: Auto-tracing for Vercel AI SDK, LangChain.js, and Anthropic SDK.
  - **GenAI**: Tracking of LLM judge costs and a new `AgentServer` class for deployment.
- **Source**: [MLflow](https://mlflow.org/releases)

## Hacker News + X radar
- **How I think about Kubernetes**: A conceptual guide viewing K8s as a "runtime for declarative infrastructure with a type system"—useful mental model for MLOps platform engineers. [Source](https://garnaudov.com/writings/how-i-think-about-kubernetes/)
- **How uv got so fast**: A deep dive into the design decisions (no `.egg` support, no `pip.conf` parsing) and standards (PEP 658) that allow `uv` to outperform `pip` by an order of magnitude. [Source](https://nesbitt.io/2025/12/26/how-uv-got-so-fast.html)

## MLOps + Production
**Witr: Explain why a process is running** — A Linux utility for tracing process causality.
- **Why it matters**: Useful for debugging zombie inference servers or mysterious sidecar containers in production.
- **Key details**:
  - Answers "Why is this running?" by building a causal chain (e.g., systemd -> pm2 -> node).
  - Works with zero configuration and is read-only/safe for production.
- **Source**: [Hacker News](https://github.com/pranshuparmar/witr)

**How uv got so fast** — Technical breakdown of the Python package manager `uv`.
- **Why it matters**: Speeding up dependency resolution directly impacts CI/CD times for ML model builds.
- **Key details**:
  - Leverages PEP 658 to fetch metadata without downloading wheels.
  - Skips legacy support (eggs) and bytecode compilation by default.
  - **Insight**: `pip`'s slowness was partly due to old standards requiring `setup.py` execution to know dependencies.
- **Source**: [Hacker News](https://nesbitt.io/2025/12/26/how-uv-got-so-fast.html)

## 3D + Texture generation
**Gaussian Splatting 3 Ways (NullSplats)** — A new tool for 3D capture and training.
- **Why it matters**: Integrates multiple state-of-the-art methods (COLMAP, Depth Anything 3, SHARP) into a single workflow.
- **Key details**:
  - **Input**: Ingests video/images, scores frames, and auto-selects subsets.
  - **Output**: Exports checkpoints as `.ply` or `.splat` for web viewers.
  - **Performance**: Depth Anything 3 method uses ~16GB VRAM; SHARP is fastest.
- **Source**: [Hacker News](https://github.com/NullandKale/NullSplats)

## Research & Ideas
**Grok and the Naked King** — Analysis of AI alignment as a political instrument.
- **Why it matters**: Challenges the technical definition of alignment, proposing it is practically impossible to separate from the creator's intent.
- **Key details**:
  - Cites the "correction" of Grok's political outputs as evidence of manual interference over autonomous alignment.
  - References 2025 research showing RLHF may fail to transfer human discretion effectively.
- **Source**: [Hacker News](https://ibrahimcesar.cloud/blog/grok-and-the-naked-king/)

## Worth a deeper read
**How uv got so fast** — A masterclass in how standardization enables performance.
- **Rationale**: For MLOps engineers, Python packaging is often the biggest pain point in containerization. This article explains *why* it has been slow (executing `setup.py`) and how modern standards (PEP 658, `pyproject.toml`) finally allowed tools like `uv` to exist. It’s a great lesson in how infrastructure improvements enable better tooling.
- **Source**: [Hacker News](https://nesbitt.io/2025/12/26/how-uv-got-so-fast.html)
