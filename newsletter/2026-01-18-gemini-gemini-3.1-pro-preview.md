> Generated: `11:27:19`
> Model: `gemini/gemini-3.1-pro-preview`

# AI/ML Daily Newsletter — 2026-01-18

## TL;DR
- **Custom CUDA optimization**: A new kernel library, Yali, outperforms Nvidia's NCCL by 2.4x for inter-GPU LLM inference tasks.
- **K8s GPU pooling**: 'Shared Device Group' introduces scheduler-level GPU sharing, offering a flexible alternative to MIG for inference workloads.
- **AI Security in CI/CD**: 'Whisper' launches to trace semantic execution flows in PRs, catching logical flaws like SQL injections that linters miss.
- **RAG vulnerabilities**: Perplexity AI's retrieval engine is reportedly being gamed by niche SEO agencies injecting faith-based sources into secular queries.
- **Edge AI in conflict**: Ukraine is deploying Hailo AI chips on Kamikaze drones to run local vision/physics models in heavily constrained environments.

## Top stories

**Show HN: Nvidia's CUDA libraries are generic and not optimized for LLM inference** — Yali is a custom CUDA kernel library delivering ultra low-latency primitives for inter-GPU communication collectives.  
- **Why it matters**: Maximizing interconnect bandwidth is a major bottleneck in LLM inference; custom kernels can extract significantly more efficiency than native vendor libraries.  
- **Key details**: 
  - Achieves 80-85% Speed-of-Light software efficiency on peer-to-peer `all_reduce_sum` over NVLINK (on 2xA100 setups).
  - Outperforms NVIDIA NCCL by 2.4x.
  - Delivers over 50x more stable tail latency.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46671252)
  - **Link**: https://github.com/Venkat2811/yali

## Watchlist updates

*No watchlist updates found in inputs today.*

## Hacker News + X radar

**Show HN: I wrote an implementation of the game Hitori using Claude Code** — A developer fully autonomously generated and deployed a web-based game using Claude Code's agent mode.  
- **Why it matters**: Highlights the speed at which fully autonomous agent loops can scaffold, build, and containerize full-stack architectures without human IDE intervention.  
- **Key details**: 
  - The LLM agent natively handled the Python backend, JavaScript frontend, authentication system, and Kubernetes deployment directly from the CLI.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46671164)
  - **Link**: https://senthil.learntosolveit.com/posts/2026/01/18/hitori.html

## MLOps + Production

**Show HN: Shared Device Group – scheduler-level GPU sharing for Kubernetes** — A Kubernetes extension that uses scheduler-level coordination rather than hardware partitioning to let multiple pods share GPUs.  
- **Why it matters**: Hardware-level GPU partitioning (like MIG) introduces operational rigidity; shifting this logic to the K8s scheduler drastically improves resource utilization for bursty inference tasks.  
- **Key details**: 
  - Uses a `SharedDeviceGroup` CRD to define logical resource pools that pods can reference via annotations.
  - The scheduler securely injects shared resources using `NVIDIA_VISIBLE_DEVICES` without needing strict hardware isolation.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46673984)
  - **Link**: https://github.com/sceneryback/shared-device-group

**Ukraine's kamikaze drones run AI vision/terminal guidance on Raspberry Pi** — Edge AI hardware like Hailo chips is enabling realtime, context-aware automations on autonomous devices without requiring cloud connectivity.  
- **Why it matters**: Executing local inference is critical for deployment reliability in edge environments facing severe thermal, power, and RF interference constraints.  
- **Key details**: 
  - Removes reliance on heavy edge compute (like Jetson Thor) or BLE-connected smartphones.
  - Highlights the new Hailo 10 processor as an ideal realtime context classifier for restricted hardware profiles.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46674834)
  - **Link**: https://www.nytimes.com/2025/12/31/magazine/ukraine-ai-drones-war-russia.html

**Show HN: Whisper – AI code reviewer that catches security issues and bugs** — An AI-powered code review tool designed to detect logical vulnerabilities like SQL injections and race conditions via execution flow tracing.  
- **Why it matters**: Most AI reviewers operate as glorified linters, while security scanners only check dependencies; Whisper tracks user input functionally to block runtime flaws directly in CI/CD.  
- **Key details**: 
  - Analyzed over 2.4 million lines in private beta, identifying 1,247 bugs with a 47-second average scan time.
  - Competes aggressively on pricing ($30/dev) and setup speed against traditional enterprise security suites.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46672977)
  - **Link**: https://www.usewhisper.dev/

## 3D + Texture generation

*No 3D + Texture generation updates found in inputs today.*

## Research & Ideas

**Tell HN: Perplexity is defaulting to religious sources for secular queries** — Users are detecting highly skewed Retrieval-Augmented Generation (RAG) results, fetching faith-based blogs for objective technical/cultural questions.  
- **Why it matters**: Exposes a fundamental vulnerability in production RAG systems where traditional "Domain Authority" indices can be manipulated to inject hallucinated or biased consensus.  
- **Key details**: 
  - One user's audit revealed 8 out of 10 citations sourced from irrelevant religious publications.
  - Specialized agencies are reportedly beginning to sell "Perplexity SEO" services explicitly to game AI search trustworthiness metrics.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46675045)

## Tools & Releases

**Show HN: Remote AI Computer Use – Securely Control Your Mac from Anywhere** — Donely is an ambient macOS AI agent that executes workflows autonomously and can now be controlled remotely via a web interface.  
- **Why it matters**: Pushing MLOps desktop automation toward secure, headless execution without exposing network vulnerabilities or relying on VPNs.  
- **Key details**: 
  - Employs Cloudflare Tunnel (`cloudflared`) to proxy traffic via an outbound-only connection, ensuring zero open network ports.
  - The stack utilizes LangGraph for multi-agent orchestration and FastAPI/MongoDB for state checkpointing.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46673378)
  - **Link**: https://donely.ai/

**Show HN: N.codes – Let users generated mini-apps in your app** — An open-source framework allowing end-users to generate sandboxed UI components inside SaaS applications using natural language.  
- **Why it matters**: Automates the frontend engineering bottleneck involved in building standard CRUD internal tools and MLOps reporting dashboards.  
- **Key details**: 
  - Ingests React/Vue components to autonomously construct a capability map mapped to existing APIs and schemas.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46674120)

**Models Handler Tool for Golang with Build in ORM and AutoSync Feature** — An ORM-based models package curated for Go that integrates an easily maintainable query builder and auto-syncing capabilities.  
- **Why it matters**: Simplifies database interaction and schema consistency for Go-based microservices driving backend infrastructure.  
- **Key details**: 
  - Features automatic database table schema synchronization.
  - Includes a component-based caching mechanism to speed up data retrieval.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46673468)

## Worth a deeper read

**Show HN: Shared Device Group – scheduler-level GPU sharing for Kubernetes**
> *Rationale*: GPU underutilization remains a massive cost sink in production MLOps. Pushing GPU multiplexing into the Kubernetes scheduler rather than relying strictly on hardware partitioning like Nvidia's MIG offers much-needed operational flexibility, especially when managing bursty LLM inference workloads.
