> Generated: `13:35:42`
> Model: `gemini/gemini-3-pro-preview`

# AI/ML Daily Newsletter — 2025-12-27

## TL;DR
- **Nvidia acquires Groq assets** in reported $20B cash deal; 90% of staff to join Nvidia.
- **Kubernetes 1.35** graduates **In-Place Pod Resize** to Stable, enabling vertical scaling without restarts.
- **MLflow v3.8.1** patches a security vulnerability allowing command injection via malicious model artifacts.
- **Nuclear AI Power**: A startup proposes using retired Navy nuclear reactors to power data centers.
- **Research**: A 12KB deterministic "AI kernel" (Bestbrain) challenges the need for GPUs in robotics.

## Top stories

**Nvidia reportedly buying Groq assets for $20B** — Massive consolidation in the inference hardware space.
- **Why it matters**: Groq’s LPUs offer high-throughput inference; Nvidia absorbing this tech (and talent) eliminates a key competitor and strengthens its inference serving stack.
- **Key details**:
  - ~90% of Groq employees expected to join Nvidia; unvested shares paid out at $20B valuation.
  - Structure involves asset purchase rather than full acquisition, potentially to navigate antitrust constraints.
  - Reports suggest Groq missed revenue targets (projected $500M down from $2B), making the exit lucrative for vested stakeholders.
- **Source**: [Hacker News] (https://news.ycombinator.com/item?id=46408104)
  - **Link**: https://www.axios.com/2025/12/28/nvidia-groq-shareholders
  - Also covered by: [Hacker News (Antitrust loophole discussion)](https://news.ycombinator.com/item?id=46403559), [Hacker News (Revenue targets)](https://news.ycombinator.com/item?id=46403041)

**Kubernetes 1.35: In-Place Pod Resize Graduates to Stable** — Vertical scaling for live workloads.
- **Why it matters**: Crucial for AI/ML workloads where restarting pods (e.g., loading large LLM weights) is expensive. Allows dynamic adjustment of CPU/RAM limits without killing the container.
- **Key details**:
  - Feature is now GA/Stable in v1.35.
  - Enables "VPA (Vertical Pod Autoscaler) without restarts" patterns.
- **Source**: [Hacker News] (https://news.ycombinator.com/item?id=46395892)
  - **Link**: https://kubernetes.io/blog/2025/12/19/kubernetes-v1-35-in-place-pod-resize-ga/?trk=comments_comments-list_comment-text

## Watchlist updates

**v3.8.1** — MLflow Security & Bug Fixes.
- **Why it matters**: Includes a critical security patch for deployments consuming untrusted model artifacts.
- **Key details**:
  - **Security**: Prevented command injection via malicious model artifacts (#19583).
  - **Fix**: Skipped registering sqlalchemy store when lib is missing.
  - **Fix**: Resolved Databricks prompt registration issues.
- **Source**: [MLflow] (https://github.com/mlflow/mlflow/releases/tag/v3.8.1)

## Hacker News + X radar

**AI data centers may soon be powered by retired Navy nuclear reactors** — Energy infrastructure shifts.
- **Why it matters**: Power availability is the primary bottleneck for scaling training clusters; dedicated nuclear sources could unlock GW-scale campuses.
- **Key details**: Startup asking DOE for loan guarantees to repurpose aircraft carrier/submarine reactors.
- **Source**: [Hacker News] (https://news.ycombinator.com/item?id=46407194)
  - **Link**: https://www.tomshardware.com/tech-industry/startup-proposes-using-retired-navy-nuclear-reactors-from-aircraft-carriers-and-submarines-for-ai-data-centers-firm-asks-u-s-doe-for-a-loan-guarantee-to-start-the-project

**Show HN: A 12KB Deterministic AI Kernel for Robotics (bestbrain-core)** — Edge efficiency.
- **Why it matters**: Contrarian approach to "AI" focusing on deterministic, auditable control loops (<1ms latency) rather than probabilistic NNs.
- **Key details**:
  - 12KB kernel size; fits in L1 cache.
  - Zero crashes across ~10k tests; no GPU required.
- **Source**: [Hacker News] (https://news.ycombinator.com/item?id=46408016)
  - **Link**: https://codeberg.org/ishrikantbhosale/bestbrain-core

**Ask HN: Can systems function correctly without memory?** — System design theory.
- **Why it matters**: Relevant for designing stateless inference services where "memory" is purely request-scoped to avoid reconciliation complexity.
- **Source**: [Hacker News] (https://news.ycombinator.com/item?id=46407773)

## MLOps + Production

**Show HN: Crossview** — Visualize Crossplane resources.
- **Why it matters**: Managing cloud infrastructure for ML platforms via Crossplane can get complex; visualization helps debug composition relationships.
- **Key details**:
  - Open-source UI for graphing compositions, claims, and managed resources.
  - Supports multi-context switching between clusters.
- **Source**: [Hacker News] (https://news.ycombinator.com/item?id=46404933)
  - **Link**: https://corpobit.com/products/clark

**How I think about Kubernetes** — Mental models for operators.
- **Why it matters**: Discusses the reality of "infra matching intent" vs the state of flux during incidents—relevant for maintaining high-uptime serving clusters.
- **Key details**:
  - Highlights the evolution of K8s from a runtime to a "pile of glue."
  - Argues for progressive application of manifests (kubectl apply -> watch) over blind CI pipelines to catch resource starvation early.
- **Source**: [Hacker News] (https://news.ycombinator.com/item?id=46396043)
  - **Link**: https://garnaudov.com/writings/how-i-think-about-kubernetes/

## Research & Ideas

**Show HN: Waycore** — Offline-first modular field computer.
- **Why it matters**: Explores "agentic AI" on the edge without internet dependence—relevant for field ML deployments.
- **Key details**:
  - OS designed for offline sensors (GPS, compass) and local model reasoning.
  - Focus on resilience and modular hardware interfaces.
- **Source**: [Hacker News] (https://news.ycombinator.com/item?id=46406486)

**Inference: When Will We Solve Intelligence** — New interview series.
- **Why it matters**: Editorial series focusing on the "gaps" in current AI (reasoning failures, grounding) and coding agents.
- **Source**: [Turing Post] (https://www.turingpost.com/p/inference2025)

## Worth a deeper read

**Kubernetes 1.35 In-Place Pod Resize** — [Link](https://kubernetes.io/blog/2025/12/19/kubernetes-v1-35-in-place-pod-resize-ga/?trk=comments_comments-list_comment-text)
- **Rationale**: For MLOps engineers, the ability to resize running pods is a game-changer. It allows for cost-efficient "right-sizing" of model inference services that have variable memory footprints or changing load patterns, without the latency spikes associated with cold starts or rolling restarts.
