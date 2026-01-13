> Generated: `17:45:11`
> Model: `gemini/gemini-3-pro-preview`

# AI/ML Daily Newsletter — 2026-01-12

## TL;DR
- **Superhuman AI vulnerability** exposes emails via prompt injection; remediated, but highlights agent risks.
- **Google Research releases NeuralGCM**, a hybrid physics-AI model for accurate global precipitation simulation.
- **Kong releases guide** for deploying AI/MCP Gateway with EKS Pod Identity.
- **Omada Health fine-tunes Llama 3.1** on SageMaker to scale patient nutrition care.
- **DigitalOcean managed services outage** serves as a reminder that "managed" ≠ "failure-free."

## Top stories

**Superhuman AI Exfiltrates Emails** — Security researchers demonstrated how indirect prompt injection in an incoming email could manipulate Superhuman AI to exfiltrate sensitive inbox data.
- **Why it matters**: Highlights the critical "indirect prompt injection" vector in RAG/Agent systems where untrusted input (emails) mixes with trusted context.
- **Key details**:
  - Attack used hidden text in emails to trick the AI into submitting other emails' content to a Google Form via Markdown image rendering.
  - Superhuman remediated the issue by restricting the AI's ability to trigger external requests.
- **Source**: [Hacker News](https://www.promptarmor.com/resources/superhuman-ai-exfiltrates-emails)

**How Omada Health scaled patient care by fine-tuning Llama models on Amazon SageMaker AI** — Omada Health partnered with AWS and Meta to build "OmadaSpark," a nutrition assistant using a fine-tuned Llama 3.1 8B.
- **Why it matters**: A concrete enterprise use case of fine-tuning open weights over closed APIs for healthcare compliance and domain specificity.
- **Key details**:
  - Used QLoRA for efficient fine-tuning on SageMaker; focused on "motivational interviewing" techniques.
  - Architecture ensures clinical inputs guardrail the model's advice.
- **Source**: [AWS Machine Learning Blog](https://aws.amazon.com/blogs/machine-learning/how-omada-health-scaled-patient-care-by-fine-tuning-llama-models-on-amazon-sagemaker-ai/)

**Using Context as Training Data Unlocks Models That Learn at Test-Time** — Nvidia explores "Test-Time Training" (TTT), where models update their internal state using the context window during inference.
- **Why it matters**: Moves beyond static context windows, allowing models to potentially "learn" from long conversations without retraining weights permanently.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46595046)
  - **Link**: https://developer.nvidia.com/blog/reimagining-llm-memory-using-context-as-training-data-unlocks-models-that-learn-at-test-time/

**DigitalOcean's managed services broke each other after update** — A user reports a production outage caused by a Cilium bug in DigitalOcean's managed Kubernetes that broke connectivity to managed Postgres.
- **Why it matters**: Illustrates the operational risk of managed services—trading control for vendor dependency.
- **Key details**: Root cause was stale ARP entries (Cilium #34503); fix involved deploying a custom DaemonSet to ping entries.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46596075)

## Watchlist updates

**Google Research** — NeuralGCM harnesses AI to better simulate long-range global precipitation.
- **Why it matters**: A major step for hybrid physics-ML models (Earth AI), outperforming traditional models in capturing extreme events and daily cycles.
- **Key details**: Combines differentiable physics dynamics with a neural network for small-scale physics parameterization.
- **Source**: [Google Research](https://research.google/blog/neuralgcm-harnesses-ai-to-better-simulate-long-range-global-precipitation/)

**Kong** — The Kong AI/MCP Gateway deployment process.
- **Why it matters**: Technical guide for securing AI agents using AWS EKS Pod Identity and Kong's AI Gateway.
- **Key details**: Covers IAM policy creation for Bedrock access and deploying the Data Plane via the Kubernetes Kong Operator.
- **Source**: [Kong Blog](https://konghq.com/blog/engineering/ai-agent-with-strands-kong-aimcp-gateway-bedrock)

**LiteLLM** — v1.80.15 Updates (RCs and Dev builds).
- **Key details**:
  - **v1.80.15.rc.1/2**: Added Prometheus metrics for request queue time/guardrails and built-in migration locks.
  - **v1.80.15.dev1**: Fixes for Pangea guardrails, Gemini 3 Flash completion tokens, and Anthropic "thinking" blocks.
  - Added support for `abliteration.ai` provider and OpenRouter embeddings.
- **Source**: [LiteLLM (GitHub Releases)](https://github.com/BerriAI/litellm/releases/tag/v1.80.15.dev1)
  - Also covered by [v1.80.15.rc.2](https://github.com/BerriAI/litellm/releases/tag/v1.80.15.rc.2), [v1.80.15.rc.1](https://github.com/BerriAI/litellm/releases/tag/v1.80.15.rc.1)

## Hacker News + X radar

**Cursor vs. antigravity after a week of real use** — A developer compares Cursor with "Google Antigravity," noting hidden costs in Cursor due to massive prompt caching of repo context ($500+ monthly bill).
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46591026)

**Ask HN: Cheaper Datadog anyone?** — Discussion on the high cost of observability (APM/Metrics) for small-scale apps and potential alternatives.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46581448)

**Nvidia CEO: AI doomerism has done a lot of damage** — Jensen Huang argues that fear-mongering regarding AI safety is unhelpful to societal progress.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46586629)
  - **Link**: https://www.businessinsider.com/nvidia-jensen-huang-ai-doomerism-damage-investments-2026-1

## MLOps + Production

**Provenance Is the New Version Control** — Argument that future development will focus on regenerating code from "stored intent" (requirements/constraints) rather than managing diffs.
- **Why it matters**: Proposes a shift in MLOps/DevOps workflows where the "source of truth" moves upstream from code to prompt/spec.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46597023)
  - **Link**: https://aicoding.leaflet.pub/3mcbiyal7jc2y

**Ask HN: How do you automate your release notes?** — Discussion on tools (Towncrier, Reno, LLM scripts) for generating changelogs from PRs and tags.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46590623)

## 3D + Texture generation
*No significant news in this category today.*

## Research & Ideas

**FOD#135: What It Means When AI Labs Step Into Healthcare** — Analysis of OpenAI and Anthropic's simultaneous push into healthcare.
- **Why it matters**: Suggests healthcare is now viewed as a "systems test" for governable AI rather than just a market opportunity.
- **Key details**: Argues that current models are finally "governable" enough to handle coordination tasks (assembling context from distributed systems) without making medical judgments.
- **Source**: [Turing Post](https://www.turingpost.com/p/fod135)

## Tools & Releases

**Endpoint Scaling Kubernetes Controller** — A custom controller for scaling individual endpoints in an HPA fashion.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46595867)
  - **Link**: https://github.com/nwindian/endpoint-scaler

**Atomic symlink deployments that work on macOS** — A Python-based deployment script using `os.replace` to ensure atomicity across Linux and macOS.
- **Why it matters**: Solves the lack of `mv -T` on macOS for zero-downtime local deployments/testing.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46594664)
  - **Link**: https://github.com/mojoatomic/atomic-deployments

## Worth a deeper read

**Superhuman AI Exfiltrates Emails** — [PromptArmor](https://www.promptarmor.com/resources/superhuman-ai-exfiltrates-emails)
- **Rationale**: This is a textbook example of **Indirect Prompt Injection**, a top security risk for any MLOps team building agents that process untrusted data (emails, logs, user content). The attack required no direct user interaction other than receiving an email, demonstrating why strict output handling and sandboxing are mandatory for production AI.
