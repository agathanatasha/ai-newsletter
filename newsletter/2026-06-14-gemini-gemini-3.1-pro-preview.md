> Generated: `12:20:56`
> Model: `gemini/gemini-3.1-pro-preview`

# AI/ML Daily Newsletter — 2026-06-14

## TL;DR
- Rio de Janeiro's newly announced 397B "homegrown" LLM was exposed as a simple weight merge of Nex and Qwen3.5.
- White House export controls have reportedly forced Anthropic to pull its "Mythos Fable" series of models.
- vLLM released `v0.23.1rc0` featuring a CI/bugfix update for Dockerfile dependency graphs.
- New tools dropped today: a free GPU requirement calculator for LLMs and Project Brain2.0 for ClaudeCode memory management.
- Cordium launched, offering an identity-based FOSS sandbox that allows zero-trust access to infrastructure without injecting secrets.

## Top stories

**Rio de Janeiro's "homegrown" LLM appears to be a merge of an existing model** — IplanRIO's 397B parameter model has been exposed as an element-wise merge of Nex-N2_pro and Qwen3.5-397B-A17B, with no evidence of original training.  
- **Why it matters**: The incident highlights the growing issue of model plagiarism and the ease with which organizations can pass off blended open-source weights as original pre-training or fine-tuning efforts.  
- **Key details**: 
  - Weight tensors are exactly a 0.6/0.4 blend of Nex and Qwen across all 60 layers.
  - With the system prompt removed, the deployed model identifies itself as "Nex, from Nex-AGI" 79% of the time.  
- **Source**: [Hacker News](https://github.com/nex-agi/Nex-N2/issues/4)

**Inside the 24 hours that led to pulling Fable 5** — New White House export controls have reportedly caused Anthropic to restrict or pull its "Mythos Fable" series of models.  
- **Why it matters**: Demonstrates the severe and immediate impact of shifting US AI export policies on leading frontier model developers.  
- **Key details**: 
  - The sudden policy shift prevents Anthropic from deploying the model under current export rules.
  - Critics argue the export bans are less about safety and more about arbitrary technological control.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=48536112)
  - **Link**: https://www.businessinsider.com/why-white-house-ordered-export-controls-anthropic-mythos-fable-2026-6

**Nvidia Is the Federal Reserve of AI** — An analysis comparing Nvidia's dominance over compute allocation to a central bank managing currency.  
- **Why it matters**: Contextualizes how AI infrastructure and the speed of model development are fundamentally reliant on Nvidia's strategic moves and supply chain distribution.  
- **Key details**: 
  - The article sparked trending discussions around the long-term sustainability and centralization of the AI hardware ecosystem.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=48536189)
  - **Link**: https://ramansharma.substack.com/p/nvidia-is-the-federal-reserve-of

## Watchlist updates

**v0.23.1rc0: [Bugfix][CI] Update Dockerfile dependency graph PNG** — A new release candidate for vLLM featuring minor bug fixes and CI improvements.  
- **Why it matters**: Important for MLOps teams tracking the bleeding edge of vLLM builds to ensure production inference stability.  
- **Key details**: 
  - Updates the Dockerfile dependency graph PNG within the CI pipeline.  
- **Source**: [vLLM](https://github.com/vllm-project/vllm/releases/tag/v0.23.1rc0)

## Hacker News + X radar

**Cosmos Claw: Hack on a Boat in SF (Nvidia Cosmos Based Social Media Manager)** — A new prototype leveraging Nvidia's Cosmos framework for automating social media management.  
- **Why it matters**: Shows early developer adoption of Nvidia's Cosmos framework for building production-like agentic workflows.  
- **Key details**: 
  - Developed during a "Hack on a Boat" event in San Francisco.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=48534519)
  - **Link**: https://github.com/manas15/cosmos-claw

## MLOps + Production

**I built a free tool that tells you if an LLM will run on your GPU** — A developer launched a free calculator to check if specific LLMs will fit into targeted GPU memory.  
- **Why it matters**: GPU VRAM estimation is a constant pain point for MLOps engineers planning local testing, quantization, or inference cluster deployments.  
- **Key details**: 
  - Hosted at slopesome.com.
  - Simplifies hardware capacity planning for models.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=48531705)
  - **Link**: https://www.slopesome.com

**Show HN: Cordium – FOSS identity-based sandbox platform with zero-trust access** — A Kubernetes-based execution environment that securely connects to infrastructure without requiring injected credentials.  
- **Why it matters**: Provides a highly secure alternative to E2B or GitHub Codespaces by relying on an identity-aware proxy outside the sandbox, keeping raw secrets (like DB passwords or API keys) safe from potential agent breakouts.  
- **Key details**: 
  - Functions as a general-purpose sandbox platform combined with baked-in ZTNA/remote-access-VPN.
  - Includes unified identity management, L7-aware access control, and visibility.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=48533784)
  - **Link**: https://github.com/octelium/cordium

## 3D + Texture generation
*No 3D/texture generation updates found in inputs today.*

## Research & Ideas

**21 years and counting of 'eight fallacies of distributed computing'** — A retrospective looking at the persistent, false assumptions developers make about network reliability and latency.  
- **Why it matters**: MLOps and distributed training/inference architectures are fundamentally distributed systems; ignoring these fallacies leads to brittle model serving and cluster failures.  
- **Key details**: 
  - Revisits the original eight fallacies (e.g., "latency is zero", "bandwidth is infinite") coined by early Sun Microsystems engineers.  
- **Source**: [Hacker News](https://blog.apnic.net/2025/12/08/21-years-and-counting-of-eight-fallacies-of-distributed-computing/)

## Tools & Releases

**Project Brain2.0–curated project memory for ClaudeCode(+ any file-reading agent)** — A curated project memory tool designed to give file-reading AI agents persistent context.  
- **Why it matters**: Enhances the context window and long-term memory retention of local coding agents, critical for developers using LLMs to refactor or build upon large codebases.  
- **Key details**: 
  - Open-source on GitHub, targeted at managing agent context natively.  
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=48526100)
  - **Link**: https://github.com/login

**Show HN: Kage – Shadow any website to a single binary for offline viewing** — A headless Chrome tool that perfectly clones static assets and strips all JavaScript for offline archiving.  
- **Why it matters**: While built for offline viewing, driving a real browser to settle the DOM before ripping out scripts is an excellent methodology for creating clean, JS-free text/HTML datasets for LLM training.  
- **Key details**: 
  - Snapshots the DOM a human would have seen, deleting all JavaScript while preserving CSS, images, and fonts.
  - Can be packed into a single standalone binary for frictionless data sharing.  
- **Source**: [Hacker News](https://github.com/tamnd/kage)

## Worth a deeper read

**21 years and counting of 'eight fallacies of distributed computing'** — As AI systems scale across multi-node GPU clusters and complex, highly concurrent serving endpoints, foundational distributed systems engineering becomes the primary bottleneck. This piece serves as a timeless reminder for MLOps engineers building resilient inference pipelines that the network is never truly reliable.
- **Source**: [Hacker News](https://blog.apnic.net/2025/12/08/21-years-and-counting-of-eight-fallacies-of-distributed-computing/)
