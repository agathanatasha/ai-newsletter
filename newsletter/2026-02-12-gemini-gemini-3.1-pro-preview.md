> Generated: `12:44:23`
> Model: `gemini/gemini-3.1-pro-preview`

# AI/ML Daily Newsletter — 2026-02-12

## TL;DR
- **Automated CUDA Kernels**: Hugging Face released a skill that allows Claude and Codex to write and benchmark production-ready hardware kernels autonomously.
- **MLflow 3.10.0rc0 Released**: Introduces automatic LLM trace cost tracking and multi-workspace organization support.
- **Langfuse v3.153.0**: Upgrades enterprise evals with LLM-as-a-judge for observations and adds Opus 4.6 pricing.
- **Blackwell Margins Plunge**: Nvidia's new hardware drops inference costs by up to 10x, questioning the viability of self-hosting open-source models.
- **MicroGPT Demystified**: Andrej Karpathy's 243-line Python implementation of GPT proves vital for understanding edge AI deployments.

## Top stories

**Custom Kernels for All from Codex and Claude** — Hugging Face has built an agent skill that enables coding LLMs to independently write, integrate, and benchmark production CUDA kernels for PyTorch.
- **Why it matters**: Writing custom GPU kernels requires massive domain expertise across hardware generations (H100, A100) and memory patterns. Automating this eliminates a major bottleneck in model optimization and serving.
- **Key details**: 
  - Tested successfully end-to-end on a diffusers pipeline and a transformers model.
  - The skill packages hardware guidelines, memory access strategies, and PyTorch binding rules into on-demand context.
  - Available via a simple `pip install` and commands like `kernels skills add cuda-kernels --claude`.
- **Source**: [Hugging Face Blog](https://huggingface.co/blog/custom-cuda-kernels-agent-skills)

## Watchlist updates

**v3.153.0** — Langfuse has released version 3.153.0, heavily expanding its evaluation engine and optimizing tracing performance.
- **Why it matters**: Deeper evaluation granularity ensures safer prompt iteration, while backend changes reduce database polling overhead in production.
- **Key details**: 
  - Adds support for running LLM-as-a-judge directly on observations and prompt experiments.
  - Persists `hasAnyTrace` directly to PostgreSQL, propagated via session to eliminate polling.
  - Adds `opus-4.6` to model pricing configurations.
- **Source**: [Langfuse](https://github.com/langfuse/langfuse/releases/tag/v3.153.0)

**v3.10.0rc0** — MLflow’s latest release candidate introduces massive updates for enterprise scaling, GenAI cost tracking, and AI Gateway observability.
- **Why it matters**: End-to-end observability and cost management are critical pain points for GenAI adoption. MLflow now directly ties gateway requests to experiments while calculating exact model spend.
- **Key details**: 
  - **Trace Cost Tracking**: Automatically extracts model info from spans and renders calculate costs in trace views.
  - **Multi-workspace support**: Adds organizational structures for scaling experiments across teams.
  - **Gateway Usage Tracking**: Delivers a new usage page to monitor AI Gateway endpoints alongside request patterns.
- **Source**: [MLflow](https://github.com/mlflow/mlflow/releases/tag/v3.10.0rc0)

## Hacker News + X radar

**AI inference costs dropped up to 10x on Nvidia's Blackwell** — The drastic reduction in inference compute costs on Blackwell chips is forcing the community to re-evaluate open-source vs. API hosting strategies.
- **Why it matters**: If API margins become razor-thin, the traditional MLOps justification for hosting complex, localized open-source models for cost-savings may evaporate.
- **Key details**: 
  - Focuses on a reported 10x efficiency gain on the newest Blackwell architecture.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46996971)
- **Link**: https://venturebeat.com/infrastructure/ai-inference-costs-dropped-up-to-10x-on-nvidias-blackwell-but-hardware-is

**Nvidia with unusually fast coding model on plate-sized chips** — Nvidia's new coding model reportedly generates code at extreme speeds, though developers question if it simply hits architectural reasoning limits faster.
- **Why it matters**: Ultra-fast inference is crucial for real-time agentic workflows, but raw token generation isn't the primary bottleneck for complex engineering tasks.
- **Key details**: 
  - Reported speeds of 1,000 tokens per second.
  - Community notes that competitors like Cerebras have already hit 3,000 tok/s on smaller models.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46996852)
- **Link**: https://arstechnica.com/ai/2026/02/openai-sidesteps-nvidia-with-unusually-fast-coding-model-on-plate-sized-chips/

**CEO Jensen Huang said he wants employees to stop coding** — Nvidia's CEO has allegedly signaled a shift away from manual programming for employees, leaning entirely into AI generation.
- **Why it matters**: Highlights the aggressive internal dogfooding of AI coding tools at leading hardware companies, though developer sentiment remains highly skeptical.
- **Key details**: 
  - Reflects a growing top-down mandate in tech giants to replace traditional SWE labor with AI oversight.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46996405)
- **Link**: https://timesofindia.indiatimes.com/technology/tech-news/after-ceo-jensen-huang-said-he-wants-employees-to-stop-coding-nvidia-give-all-its-30000-engineers-access-to/articleshow/128254883.cms

## MLOps + Production

**IterX: AI can optimize code reated to infrastructure, CUDA, DBs, and AI/ML Ops** — IterX is a new optimization engine designed to integrate with code agents to automatically enhance high-performance computing environments.
- **Why it matters**: Performance tuning is often manual and tedious; IterX lets developers define reward signals while agents handle the complex system integration logic.
- **Key details**: 
  - Supports workflows alongside Claude Code or Cursor.
  - Targets infrastructure, CUDA kernels, and databases.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46998487)
- **Link**: https://iterx.deep-reinforce.com

**Show HN: Yori – Isolating AI Logic into "Semantic Containers"** — Yori acts as a structural firewall for AI coding, sandboxing LLM-generated code inside specific `$${ ... }$$` blocks within a host file.
- **Why it matters**: Solves the critical "All-or-Nothing" problem where AI tools unpredictably rewrite stable host architecture, giving MLOps engineers safe, isolated prompt injection.
- **Key details**: 
  - Works locally via a C++17 wrapper.
  - Includes a self-healing retry loop that automatically feeds compilation errors back to the LLM.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46998870)

**Show HN: Software Design – ADRs, arch tests, patterns** — A newly curated list of 106 resources focused heavily on code-level architecture, module verification, and technical documentation.
- **Why it matters**: Building reliable ML infrastructure requires rigorous design constraints; this repository compiles tools to enforce those rules programmatically.
- **Key details**: 
  - Includes 14 real-world Architecture Decision Record (ADR) examples from Kubernetes, Spotify, and Stripe.
  - Highlights CI verification tools like ArchUnit (Java) and Konsist (Kotlin).
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46998492)
- **Link**: https://github.com/QDenka/awesome-software-design

## 3D + Texture generation
*No updates in this category today.*

## Research & Ideas

**Show HN: A video agent with Canvas2D code-gen and generative capabilities** — GliaDirector pairs AI-generated footage with a programmatic code-generation agent that writes raw Canvas2D overlays from scratch.
- **Why it matters**: Directly writing Canvas code grants AI precise, predictable control over motion design and composites, bypassing the spatial and temporal inconsistencies of purely generative pixel models.
- **Key details**: 
  - Capable of performing FFT analysis on audio tracks to create beat-reactive programmatic animations.
  - The agent dynamically writes its own editing UI to expose runtime controls to the user.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46992474)
- **Link**: https://gliadirector.com/?referral=hn1000

## Tools & Releases

**Show HN: Roe.md generate your own OpenClaw-like bot from a single Markdown file** — A minimalist proof-of-concept that allows developers to spin up a custom, self-building AI assistant strictly defined via a single Markdown file.
- **Why it matters**: Demonstrates the growing power of "vibe coding," where complex agentic architectures are replaced by high-context prompting without heavy framework dependencies.
- **Key details**: 
  - Tested successfully via CLI with a local 20B model (via LM Studio) and larger APIs like Kimi-2.5.
  - Python currently proves to be the most reliable target language for the agent's code execution.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46999010)
- **Link**: https://github.com/guld/ROE.md

## Worth a deeper read

**Show HN: MicroGPT in 243 Lines – Demystifying the LLM Black Box** — Andrej Karpathy's `microgpt` implements a complete GPT algorithm from scratch in exactly 243 lines of pure, dependency-free Python.
- **Why it matters**: Understanding the atomic components of transformers is strictly required to build the next generation of highly optimized, low-latency edge AI systems.
- **Key details**: 
  - Implements an Autograd Engine, an Adam optimizer, and raw GPT-2 primitives (RMSNorm, Multi-head Attention) without standard CUDA/framework abstractions.
  - **Rationale**: For MLOps practitioners concerned with deployment footprint and data privacy, stripping away framework bloat is the first step toward specialized, decentralized on-device intelligence.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46998295)
