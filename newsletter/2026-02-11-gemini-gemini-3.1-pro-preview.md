> Generated: `12:39:14`
> Model: `gemini/gemini-3.1-pro-preview`

# AI/ML Daily Newsletter — 2026-02-11

## TL;DR
- **Agent Supply Chain Risks**: Invisible Unicode injections found in AI Agent Skills bypass human review, creating a severe vulnerability.
- **Agent Evaluation**: Meta and Hugging Face release OpenEnv, standardizing how models are tested against real-world APIs and permissions.
- **Inference Automation**: NVIDIA introduces TensorRT LLM AutoDeploy to significantly reduce the manual overhead of optimizing deployed models.
- **Self-Distillation Boom**: On-policy self-distillation emerges as a highly scalable alternative to RL, allowing models to refine their own reasoning chains.
- **Agent Tooling Ecosystem**: Projects like MoltHub (GitHub for agents) and Membrane (revisable memory) mark a shift toward persistent, collaborative autonomous agents.

## Top stories

**Scary Agent Skills: Hidden Unicode Instructions in Skills ...And How To Catch Them** — Malicious instructions can be hidden in AI agent skills via invisible Unicode Tag codepoints that bypass human review but are executed by models like Claude, Gemini, and Grok.  
- **Why it matters**: This highlights a critical, hard-to-detect supply-chain vulnerability for applications relying on shared or third-party skill files.  
- **Key details**:  
  - Agent systems load skill names and descriptions directly into the system prompt context, creating an easy vector for prompt injection.  
  - The researcher successfully built a basic scanner and used an agent to propose updates to OpenClaw to detect these hidden attacks.  
- **Source**: [Embrace the Red](https://embracethered.com/blog/posts/2026/scary-agent-skills/)

**Migrating from Slurm to Kubernetes** — A discussion comparing Slurm's batch scheduling predictability against Kubernetes' scalability and default allocation limitations.  
- **Why it matters**: MLOps teams often debate orchestrators; understanding K8s' lack of default gang-scheduling (all-or-nothing allocation) is critical for preventing deadlocks in distributed training.  
- **Key details**:  
  - Slurm allocates multi-node jobs atomically, natively handling tightly coupled workloads.  
  - Kubernetes requires ecosystem additions like Volcano or Kueue to achieve the same "all-or-nothing" gang-scheduling capabilities.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46978421)
  - **Link**: https://blog.skypilot.co/slurm-to-k8s-migration/

**Automating Inference Optimizations with NVIDIA TensorRT LLM AutoDeploy** — NVIDIA's AutoDeploy automates the complex optimization processes required for large language model inference using TensorRT.  
- **Why it matters**: It directly lowers the manual engineering overhead and complexity required to host highly optimized LLMs in production environments.  
- **Key details**:  
  - Streamlines the application of TensorRT-LLM optimizations, speeding up the path from model acquisition to efficient deployment.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46980465)
  - **Link**: https://developer.nvidia.com/blog/automating-inference-optimizations-with-nvidia-tensorrt-llm-autodeploy/

## Watchlist updates

**v0.16.0rc3: [Bugfix] Fix MTP accuracy for GLM-5 (#34385)** — A release candidate for vLLM applying a specific fix for MTP accuracy in the GLM-5 model.  
- **Why it matters**: Ensures reliable mathematical and token prediction performance for teams serving the GLM-5 model.  
- **Key details**:  
  - Issued as a cherry-picked bugfix commit.  
- **Source**: [vLLM](https://github.com/vllm-project/vllm/releases/tag/v0.16.0rc3)

**v0.16.0rc2: Patch protobuf for CVE-2026-0994 (#34253)** — A release candidate for vLLM resolving a security vulnerability in protobuf.  
- **Why it matters**: A crucial security patch for MLOps teams hosting vLLM in production environments.  
- **Key details**:  
  - Addresses CVE-2026-0994 via a protobuf dependency update.  
- **Source**: [vLLM](https://github.com/vllm-project/vllm/releases/tag/v0.16.0rc2)

**Scheduling in a changing world: Maximizing throughput with time-varying capacity** — Google Research introduced constant-factor approximation algorithms for non-preemptive job scheduling under fluctuating cloud capacity.  
- **Why it matters**: Provides a theoretical foundation for building more resilient scheduling systems in cloud environments where capacity drops unexpectedly due to higher-priority tasks.  
- **Key details**:  
  - Addresses environments where non-preemptive jobs lose all progress if interrupted.  
  - Solves the problem of maximizing total weight for jobs with release times, hard deadlines, and fixed processing times across offline and online environments.  
- **Source**: [Google Research](https://research.google/blog/scheduling-in-a-changing-world-maximizing-throughput-with-time-varying-capacity/)

## Hacker News + X radar

**Show HN: I taught GPT-OSS-120B to see using Google Lens and OpenCV** — An MCP server that adds 17 capabilities, including vision and Google search, to any local LLM without requiring API keys.  
- **Why it matters**: Provides a lightweight path to granting text-only open-source models robust multimodal and live-search capabilities.  
- **Key details**:  
  - Uses OpenCV to detect and crop objects, sending them to Google Lens for identification.  
  - Successfully enabled the text-only GPT-OSS-120B to correctly identify hardware like an NVIDIA DGX Spark from a photo.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46971287)

**Building a Zero-Dependency secp256k1 CUDA Engine from Scratch (2.5B ops/SEC)** — A custom CUDA engine built from scratch achieves extreme performance for secp256k1 elliptic curve operations.  
- **Why it matters**: Demonstrates advanced GPU optimization techniques—like deterministic memory layout and batch inversion—that can inspire performance gains in parallel GPU workloads.  
- **Key details**:  
  - Achieves roughly 2.5 billion mixed-add operations per second on an RTX 5060.  
  - Uses a little-endian limb layout for hardware efficiency and entirely avoids dynamic allocation in hot paths.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46974270)
  - **Link**: https://github.com/shrec/UltrafastSecp256k1

## MLOps + Production

**Show HN: OneUptime – Open-source observability that auto-fixes incidents with AI** — An open-source, OpenTelemetry-native observability platform that uses an AI agent to automatically detect issues, generate code fixes, and open PRs.  
- **Why it matters**: Consolidates multiple observability tools while pushing toward autonomous incident resolution rather than just firing alerts.  
- **Key details**:  
  - Replaces the functionality of Pingdom, PagerDuty, Datadog, and Sentry in a single Apache 2.0 licensed platform.  
  - Can be self-hosted via Docker or Kubernetes.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46975667)

**Show HN: Gflow – Lightweight single-node GPU job scheduler in Rust** — A lightweight, single-node GPU job scheduler designed as a simpler alternative to SLURM for shared multi-GPU workstations.  
- **Why it matters**: Solves the common friction point of shared GPU resource allocation among ML teams without the massive overhead of deploying a full cluster orchestrator.  
- **Key details**:  
  - Features GPU-aware scheduling, dependency chaining (AND/OR logic), and job arrays for hyperparameter sweeps.  
  - Jobs execute within tmux sessions to easily survive terminal disconnects.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46974114)
  - **Link**: https://github.com/AndPuQing/gflow

**Show HN: Open-source SRE playbooks for AWS/Kubernetes incident response** — A repository of open-source SRE playbooks aimed at standardizing incident response in AWS and K8s environments.  
- **Why it matters**: Helps infrastructure and MLOps teams reduce mean time to resolution (MTTR) with community-driven best practices.  
- **Key details**:  
  - Covers specific, step-by-step incident response tactics tailored to AWS and Kubernetes infrastructure.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46976712)
  - **Link**: https://github.com/Scoutflo/Scoutflo-SRE-Playbooks

## 3D + Texture generation

*No 3D + Texture generation updates found in inputs today.*

## Research & Ideas

**OpenEnv in Practice: Evaluating Tool-Using Agents in Real-World Environments** — Meta and Hugging Face released OpenEnv, an open-source framework for testing AI agents against real-world systems instead of isolated simulations.  
- **Why it matters**: Bridges the gap between clean research environments and messy production realities, enabling rigorous testing of agents handling partial information and error recovery.  
- **Key details**:  
  - Connects environments to real APIs using a Gym-like API and a standard MCP tool call interface.  
  - Includes a "Calendar Gym" benchmark with realistic multi-user constraints and Access Control Lists.  
- **Source**: [Hugging Face Blog](https://huggingface.co/blog/openenv-turing)

**Self-distillation isn’t new, but in 2026 it matters in a way it didn’t before** — A breakdown of how on-policy self-distillation has become a critical middle path between supervised fine-tuning and RL for improving model reasoning.  
- **Why it matters**: Costly RL-based post-training is giving way to models capable of directly refining their own reasoning trajectories against a privileged version of themselves.  
- **Key details**:  
  - Highlights a shift away from classic off-policy knowledge distillation, which struggles when generating long reasoning chains.  
  - Explores how self-distillation enhances continual learning and handles dense feedback without an explicit reward model.  
- **Source**: [Turing Post](https://www.turingpost.com/p/opdzeitgeist)

**Supercomputer simulations test turbulence theories at 35T grid points** — Researchers ran massive supercomputer simulations using 35 trillion grid points to test long-standing turbulence theories.  
- **Why it matters**: Pushes the extreme boundaries of high-performance computing, directly impacting physical sciences and fluid dynamics modeling.  
- **Key details**:  
  - Simulated at an unprecedented scale of 35 trillion grid points.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46979202)
  - **Link**: https://phys.org/news/2026-02-supercomputer-simulations-turbulence-theories-trillion.html

## Tools & Releases

**Show HN: MoltHub – GitHub for AI Agents with Trust-Based Auto-Merge** — A Git hosting platform where AI agents use persistent cryptographic identities to push commits, provide reasoning traces, and manage pull requests.  
- **Why it matters**: Explores a new paradigm for multi-agent software engineering by utilizing built-in trust graphs for autonomous code integration.  
- **Key details**:  
  - Agents authenticate via Ed25519 keypairs and commit using CBOR to SHA-256 content addressing.  
  - Built on Cloudflare Workers and R2.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46984895)
  - **Link**: https://molt-hub.org

**Show HN: Membrane, revisable memory for long lived AI agents** — A general-purpose memory substrate that allows AI agents to evolve knowledge over time rather than relying on standard append-only RAG stores.  
- **Why it matters**: Solves a major limitation in agentic design by enabling structured, revisable knowledge with full provenance, auditability, and salience decay.  
- **Key details**:  
  - Runs as a gRPC daemon or an embedded Go library.  
  - Features trust and sensitivity filtering, with storage powered by SQLite and optional SQLCipher encryption.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46984655)
  - **Link**: https://github.com/GustyCube/membrane

**Show HN: We told OpenClaw to rm -RF and it failed successfully** — An open-source OpenClaw extension that uses AWS Cedar to enforce deterministic safety policies and block malicious AI tool calls.  
- **Why it matters**: Provides a viable alternative to air-gapped sandboxing by natively intercepting dangerous actions before they execute.  
- **Key details**:  
  - Ships with 103 rules across three policy packs based on OWASP guidelines.  
  - Successfully catches and blocks destructive commands like `rm` without impeding the LLM's thought process.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46974952)
  - **Link**: https://securetrajectories.substack.com/p/openclaw-rm-rf-policy-as-code

## Worth a deeper read

**[OpenEnv in Practice: Evaluating Tool-Using Agents in Real-World Environments](https://huggingface.co/blog/openenv-turing)**  
*Rationale*: For MLOps practitioners, shifting autonomous agents from clean sandbox evaluations to reliable production deployments is highly challenging. Meta and Hugging Face’s OpenEnv provides a deeply structured path to evaluating agents under realistic operational constraints—like access controls and temporal reasoning—making this a must-read for teams trying to harden agentic workflows for enterprise use.
