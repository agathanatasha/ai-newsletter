> Generated: `13:22:42`
> Model: `gemini/gemini-3.1-pro-preview`

# AI/ML Daily Newsletter — 2026-02-25

## TL;DR
- **vLLM v0.16.0 released**, bringing full support for Async scheduling, Pipeline Parallelism, and a new WebSocket-based Realtime API for audio.
- **AWS optimizations for vLLM Multi-LoRA** enable highly efficient serving of open-source MoE models on SageMaker and Bedrock, cutting down idle GPU costs.
- **Kong maps its AI Gateway and Context Mesh** to Gartner’s recommendations for managing MCP registries and unifying enterprise context.
- **DeepSeek reportedly restricts access** to its latest AI models on NVIDIA and AMD hardware in a bid to boost Huawei's AI infrastructure ecosystem.
- **Nvidia posts a $120B fiscal year profit**, driven by continued, massive demand for AI training and inference compute.

## Top stories

**Efficiently serve dozens of fine-tuned models with vLLM on Amazon SageMaker AI and Amazon Bedrock** — AWS has partnered with the vLLM community to develop efficient Multi-LoRA serving for popular open-source Mixture of Experts (MoE) models.  
- **Why it matters**: This solves the costly issue of paying for idle GPU capacity; by injecting small, trainable adapters into frozen base weights, multiple fine-tuned models can share a single GPU and swap adapters per request.  
- **Key details**:  
  - Supported for MoE model families including GPT-OSS, Qwen3-MoE, DeepSeek, and Llama MoE in vLLM 0.15.0+.  
  - Amazon-specific optimizations deliver 19% higher Output Tokens Per Second (OTPS) and 8% lower Time To First Token (TTFT) for GPT-OSS 20B.  
- **Source**: [AWS Machine Learning Blog](https://aws.amazon.com/blogs/machine-learning/efficiently-serve-dozens-of-fine-tuned-models-with-vllm-on-amazon-sagemaker-ai-and-amazon-bedrock/)

**DeepSeek withholds latest AI model from Nvidia, AMD** — DeepSeek is reportedly restricting its newest models from running optimally on US-designed chips to favor Huawei hardware.  
- **Why it matters**: This represents a major geopolitical shift in the AI infrastructure stack, potentially forcing API providers to adopt Huawei hardware and accelerating hardware-specific engine optimizations in tools like vLLM and llama.cpp.  
- **Key details**:  
  - Aims to encourage API hosting providers to buy Huawei hardware.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47161026)
  - **Link**: https://www.reuters.com/world/china/deepseek-withholds-latest-ai-model-us-chipmakers-including-nvidia-sources-say-2026-02-25/

**Nvidia's Quarterly Profit Hits $43B on Strong AI Chips Sales** — Nvidia reported a massive quarterly profit driven by insatiable infrastructure demand, solidifying general-purpose GPUs as the current baseline for both training and inference.  
- **Why it matters**: Despite emerging specialized hardware, the sheer volume of Nvidia GPUs being deployed (with customers paying high premiums for capacity) ensures their dominance in the short term.  
- **Key details**:  
  - Total profit for the fiscal year reached $120 billion, up from $4.4 billion just three years ago.  
  - Customers are reportedly paying 50% to 100% premiums to secure urgent capacity.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47159181) *(Also covered by [Hacker News](https://news.ycombinator.com/item?id=47158799))*
  - **Link**: https://www.nytimes.com/2026/02/25/technology/nvidia-earnings.html

**Mixture of Experts (MoEs) in Transformers** — Hugging Face published a comprehensive technical guide detailing how MoE architectures decouple model parameter size from inference latency.  
- **Why it matters**: MoEs have become the industry standard for pushing past the compute and latency limits of dense scaling, directly improving deployment feasibility and iteration speed for MLOps teams.  
- **Key details**:  
  - Uses a router to activate only a small subset of "expert" sub-networks per token.  
  - GPT-OSS 20B uses only ~3.6B active parameters per token, enabling speeds of ~115 tokens/second on consumer hardware like an M3 Ultra Mac.  
- **Source**: [Hugging Face Blog](https://huggingface.co/blog/moe-transformers)

## Watchlist updates

**v0.16.0** — vLLM's latest release introduces massive core engine upgrades including full support for Async scheduling and Pipeline Parallelism.  
- **Why it matters**: These structural improvements significantly increase throughput while introducing new capabilities for multimodal inference (like streaming audio) and improved RLHF workflows.  
- **Key details**:  
  - Delivers a 30.8% end-to-end throughput improvement and 31.8% TPOT improvement.  
  - Deprecates IPEX in favor of `vllm-xpu-kernels` and introduces a new WebSocket-based Realtime API.  
  - Adds native NCCL-based weight syncing and engine pause/resume capabilities.  
- **Source**: [vLLM](https://github.com/vllm-project/vllm/releases/tag/v0.16.0)

**The platform enterprises need to compete** — Kong positions its AI Gateway, Context Mesh, and Developer Portal as the necessary stack for managing and governing contextual AI orchestration.  
- **Why it matters**: Opening up enterprise context (APIs, events, and data) to AI agents without proper governance creates massive compliance and cost risks; Kong maps its existing API/Event infrastructure directly to Gartner's recommendations for managing MCP servers.  
- **Key details**:  
  - Unifies synchronous API traffic, asynchronous event streams, and AI-native protocols (MCP) under one security and orchestration umbrella.  
- **Source**: [Kong Blog](https://konghq.com/blog/enterprise/the-platform-enterprises-need-to-compete) *(Also covered by [Kong Blog](https://konghq.com/blog/enterprise/the-context-economy))*

## Hacker News + X radar

**Making MCP cheaper via CLI** — A developer highlights the context-window bloat caused by the Model Context Protocol (MCP) and proposes using tiny CLI shims instead.  
- **Why it matters**: Because MCP tools often send extensive descriptions and JSON dumps on every request, they quickly exhaust context limits; CLI tools can be piped through tools like `jq` to process data chunk-by-chunk.  
- **Key details**:  
  - The author points out that a single GitHub Copilot VSCode extension can load ~20 MCP tools, bloating context heavily.  
  - Proposes communicating with a single system-level MCP server via a lightweight bash client over unix sockets.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47157398)
  - **Link**: https://kanyilmaz.me/2026/02/23/cli-vs-mcp.html

**Testing "Raw" GPU Cache Latency** — A new hardware benchmark tests direct GPUDirect cache access latency on modern accelerators.  
- **Why it matters**: Navigating cache hits and raw memory bandwidth limitations is fundamental to optimizing inference stacks, especially for large KV-cache workloads.  
- **Key details**:  
  - Exposes raw latency metrics to help developers understand the physical bottlenecks of parameter and KV cache movement.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47161708)
  - **Link**: https://clamtech.org/?dest=gpudirectlatency

**I don't know how you get here from “predict the next word”** — An HN discussion explores how parallel subagents and massive context windows are replacing human code reviews for complex codebases.  
- **Why it matters**: Shows that scaling compute at inference time—via recursive subagents and exhaustive multi-pass reviews—can solve functional correctness tasks that single-shot prompts fail at.  
- **Key details**:  
  - Highlights services charging up to $50 for exhaustive, hour-long AI reviews.  
  - Developers report successfully replacing human review for non-functional coding rules by running dozens of parallel CLI agents.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47162059)
  - **Link**: https://www.grumpy-economist.com/p/refine

## MLOps + Production

**Building intelligent event agents using Amazon Bedrock AgentCore and Amazon Bedrock Knowledge Bases** — AWS details a serverless architecture for deploying production-grade, highly concurrent event assistants.  
- **Why it matters**: It moves past fragile RAG prototypes by leveraging AgentCore for multi-IDP authentication (Cognito/Okta), session isolation, and long-term user preference memory without custom infrastructure.  
- **Key details**:  
  - Links interactions to specific sessions using bearer tokens, ensuring secure context retrieval across multiple days or interactions.  
- **Source**: [AWS Machine Learning Blog](https://aws.amazon.com/blogs/machine-learning/building-intelligent-event-agents-using-amazon-bedrock-agentcore-and-amazon-bedrock-knowledge-bases/)

## 3D + Texture generation

*No updates found in inputs today.*

## Research & Ideas

**Show HN: Mamba3-minimal – PyTorch implementation of Mamba-3** — A developer reverse-engineered the complex Mamba-3 paper into a readable, C++-free PyTorch implementation that runs natively on Mac, CPU, and CUDA.  
- **Why it matters**: Official State Space Model (SSM) implementations rely on heavily optimized, opaque CUDA/Triton kernels; this provides a "Rosetta Stone" to understand the matrix math behind the architecture.  
- **Key details**:  
  - Implements Trapezoidal Discretization, Complex-Valued SSMs (fixing Mamba-2's failure on state-tracking parity tasks), and MIMO rank-expansion.  
  - Hits 100% accuracy on parity tasks and extrapolates to length 64.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47154922)
  - **Link**: https://github.com/VikramKarLex/mamba3-minimal

## Tools & Releases

**Show HN: Provision Stateless GPU Compute with Claude Code's Remote Control** — `terradev-mcp` is a new tool that allows local Claude Code agents to deploy and manage multi-cloud GPU instances via conversational language.  
- **Why it matters**: Represents a powerful combination of local agent capabilities and MLOps, allowing engineers to automate complex infrastructure setups (like spot instance discovery and NUMA-aware clusters) seamlessly.  
- **Key details**:  
  - Automates finding cheap spot A100s, compressing datasets for egress optimization, and deploying GPU snapshots for fast cold starts.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47159549)
  - **Link**: https://github.com/theoddden/terradev-mcp

**Show HN: Ing-switch – migrate from ingress-Nginx to Traefik or Gateway API** — A CLI tool mapping 50+ NGINX annotations to simplify migrating complex ingress deployments to Traefik or Kubernetes Gateway API.  
- **Why it matters**: With `ingress-nginx` entering maintenance mode, migrating complex configurations—like rate limits, sticky sessions, and auth-urls—is a highly manual and error-prone pain point for Kubernetes admins.  
- **Key details**:  
  - Analyzes per-ingress, per-annotation compatibility and generates complete GatewayClass, Gateway, and HTTPRoutes outputs.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47154654)
  - **Link**: https://github.com/saiyam1814/ing-switch

## Worth a deeper read

**Quick answer: What are the Inference Chip Wars?** — An analysis of the transition from general-purpose GPUs to inference-specialized hardware competing heavily on cost-per-token and latency.  
- **Why it matters**: MLOps engineers planning future compute stacks need to understand how startups like Taalas (model-as-silicon) and MatX (LLM-first accelerators) compare against the safety of Nvidia's flexible GPU ecosystem.  
- **Key details**:  
  - Argues that fast-changing, multi-model stacks will likely stick to GPUs, while highly stable, massive-scale inference workloads will migrate toward specialized hardware.  
- **Source**: [Turing Post](https://www.turingpost.com/p/taalas)
