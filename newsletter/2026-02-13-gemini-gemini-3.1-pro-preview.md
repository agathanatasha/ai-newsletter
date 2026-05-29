> Generated: `12:47:19`
> Model: `gemini/gemini-3.1-pro-preview`

# AI/ML Daily Newsletter — 2026-02-13

## TL;DR
* OpenAI has reportedly deployed an unusually fast coding model running on custom, non-Nvidia "plate-sized" silicon.
* Hugging Face detailed a new approach using Codex and Claude to write custom CUDA kernels, democratizing hardware-level optimizations.
* A major community discussion emerged on practical kill switches for runaway AI agents in production.
* New security tools GuardLLM and Settld dropped today, introducing robust app-layer firewalls and escrow-based API payment verification for agents.
* Lucid's new adversarial verification layer promises to catch mathematically inevitable LLM code hallucinations before they merge.

## Top stories

**OpenAI sidesteps Nvidia with unusually fast coding model on plate-sized chips** — OpenAI is reportedly utilizing massive custom chips to run a highly performant new coding model.
- **Why it matters**: Marks a significant pivot in the AI hardware landscape, showcasing a viable, high-speed alternative to Nvidia's dominance for inference workloads.
- **Key details**:
  - The model runs on custom "plate-sized chips" (likely wafer-scale hardware like Cerebras).
  - Delivers unusually fast performance specifically tuned for coding tasks.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47006647) (also covered by [another HN thread](https://news.ycombinator.com/item?id=47001301))
- **Link**: https://arstechnica.com/ai/2026/02/openai-sidesteps-nvidia-with-unusually-fast-coding-model-on-plate-sized-chips/

**Custom Kernels for All from Codex and Claude** — Hugging Face demonstrates how to leverage LLMs as agents to write custom CUDA kernels.
- **Why it matters**: Lowers the barrier to entry for MLOps engineers looking to optimize inference latency and memory management without needing specialized low-level hardware expertise.
- **Key details**:
  - Treats custom CUDA programming as an "agent skill" executable by models like Codex and Claude.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47006296)
- **Link**: https://huggingface.co/blog/custom-cuda-kernels-agent-skills

## Watchlist updates

*No watchlist updates found in inputs today.*

## Hacker News + X radar

**Tachyum forced to shutter R&D office due to unpaid rent, wages, and taxes** — Semiconductor startup Tachyum is closing its doors amid severe financial distress.
- **Why it matters**: Serves as a cautionary tale for the AI hardware market, demonstrating the immense capital and operational difficulty of challenging incumbent accelerator giants.
- **Key details**:
  - Tachyum previously claimed its Prodigy chip would offer a 21x performance leap over Nvidia's Rubin Ultra.
  - The closure is driven by unpaid rent, missing wages, and tax issues.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47003729)
- **Link**: https://www.tomshardware.com/tech-industry/semiconductors/tachyum-forced-to-shutter-r-and-d-office-due-to-unpaid-rent-wages-and-taxes-firm-still-claims-forthcoming-prodigy-chip-will-have-a-21x-performance-leap-on-nvidia-rubin-ultra

## MLOps + Production

**Ask HN: How do you shut down misbehaving AI in production?** — A community deep-dive into practical kill switches for LLM-backed systems experiencing prompt loops or runaway spend.
- **Why it matters**: Uncovers a critical gap in MLOps: while observability (traces, logs, costs) is strong, incident response for autonomous agents remains largely manual and poorly defined.
- **Key details**:
  - Explores failure modes like downstream service cascading, data leakage, and tool abuse.
  - Highlights common but flawed manual shutdown mechanisms like feature flagging, API key revocation, and upstream rate-limiting.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47002748)

**The easiest way to run Claude Code on Kubernetes** — An Axon-based deployment pattern for sandboxing Claude's coding agent inside isolated Kubernetes pods.
- **Why it matters**: Solves the security nightmare of running autonomous coding agents locally with high permissions where they could wipe filesystems or conflict with parallel runs.
- **Key details**:
  - Runs the agent in full auto mode (`--dangerously-skip-permissions`).
  - Contains execution entirely within ephemeral K8s pods.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47003140)
- **Link**: https://github.com/axon-core/axon

**Zero-Downtime Ingress Controller Migration in Kubernetes** — A technical guide to migrating Kubernetes ingress controllers without dropping traffic.
- **Why it matters**: Critical infrastructure knowledge for MLOps engineers managing high-availability model serving endpoints and API gateways.
- **Key details**:
  - Details step-by-step routing transitions to ensure zero downtime during cluster networking upgrades.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47005274)
- **Link**: https://georg-schwarz.com/blog/zero-downtime-ingress-controller-migration-kubernetes/

## 3D + Texture generation

*No relevant updates in this category today.*

## Research & Ideas

**Show HN: A text-only reasoning core for LLMs (MIT, system prompt and self-test)** — The WFGY Core 2.0 uses a highly structured, math-heavy system prompt to enforce multi-step reasoning stability.
- **Why it matters**: Offers a lightweight, tool-free approach to reduce hallucinations and maintain semantic structure in long-context interactions without needing to fine-tune the base model.
- **Key details**:
  - Employs calculated "tension" thresholds (e.g., safe < 0.40, danger > 0.85) to dynamically govern the model's structural progression.
  - Improves constraints and relation mapping across standard tasks and image prompting.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47011530)
- **Link**: https://github.com/onestardao/WFGY

## Tools & Releases

**Show HN: GuardLLM, hardened tool calls for LLM apps** — A minimal Python library that provides application-layer isolation and firewalling for agentic tool calls.
- **Why it matters**: Shifts defense against prompt injection from the model layer (which is inherently flawed) to the application layer via structural isolation.
- **Key details**:
  - Features a deny-by-default tool firewall and request binding to prevent replay and argument substitution attacks.
  - Includes exfiltration detection that scans outbound tool arguments for secret patterns and verbatim prompt overlaps.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47010964)
- **Link**: https://github.com/mhcoen/guardllm

**Show HN: Verify-before-release x402 gateway for AI agent transactions** — Settld is an escrow gateway that intercepts HTTP 402 payments, ensuring work is verified before agents are paid.
- **Why it matters**: Solves the "trust and hope" problem in agent-to-agent transactions by introducing deterministic policy evaluation and cryptographic settlement receipts.
- **Key details**:
  - Operates as a drop-in Docker reverse proxy (`settld/x402-gateway`) that intercepts 402 Payment Required responses.
  - Issues tamper-evident, offline-verifiable Ed25519 signature hash-chained event logs for every transaction.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47011510)

## Worth a deeper read

**Show HN: Lucid – Catch hallucinations in AI-generated code before they ship** — An evaluation framework that extracts implicit functional claims from AI-generated code and verifies them via an adversarial AI pass against the actual implementation.
- **Why it matters**: Acknowledges that LLM hallucinations are mathematically inevitable, shifting the focus from "prompting it away" to building automated, adversarial verification directly into CI/CD pipelines.
- **Key details**:
  - Boosted HumanEval benchmark pass@5 to 100% (from 86.6%) and SWE-bench to 30.3% (from 18.3%).
  - Available as an MCP Server (compatible with Claude Code/Cursor), a GitHub Action, or a CLI tool.
- **Rationale**: MLOps relies entirely on dependable automation. Blindly trusting agent-generated code is an enormous production risk; Lucid provides a structured, adversarial approach to pipeline validation that seamlessly integrates into existing DevOps workflows.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=47011695)
- **Link**: https://github.com/gtsbahamas/hallucination-reversing-system
