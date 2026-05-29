> Generated: `12:12:00`
> Model: `gemini/gemini-3.1-pro-preview`

# AI/ML Daily Newsletter — 2026-02-02

## TL;DR
- **Kong unveils an MCP Service Registry**, upgrading AI agent tool discovery to an enterprise tier.
- **Axiomeer launches an open marketplace** for AI agents, adding trust and cost routing capabilities over standard MCP protocols.
- **Market tensions surface** between Nvidia, Oracle, and OpenAI, signaling potential shifts in the AI infrastructure landscape.
- **ClickHouse releases its official Kubernetes Operator**, simplifying analytical database deployments for MLOps teams.
- **New tooling for K8s** includes an eBPF-based DNS mesh and the Zap-Operator for native security scanning.

## Top stories

**What Oracle Has to Lose from OpenAI and Nvidia's Rocky Relationship** — Rising tensions and warnings between AI infrastructure giants are testing investor faith in the broader AI hardware trade.
- **Why it matters**: Cloud providers and GPU manufacturers form the backbone of the MLOps ecosystem; shifting alliances or financial turbulence could impact accelerator availability, pricing, and enterprise AI strategies.
- **Key details**:
  - Oracle faces potential fallout from the rocky relationship between OpenAI and Nvidia.
  - Nvidia is actively defending its AI deals and pushing back against media comparisons to Enron.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46865234)
  - **Link**: https://www.wsj.com/tech/ai/what-oracle-has-to-lose-from-openai-and-nvidias-rocky-relationship-b1ec1e9d
  - *Also covered by [Hacker News (Morningstar)](https://news.ycombinator.com/item?id=46863972) and [Hacker News (The Guardian)](https://news.ycombinator.com/item?id=46865317).*

## Watchlist updates

**Kong MCP Registry Tech Preview** — Kong has introduced a centralized Model Context Protocol (MCP) Service Registry to enable dynamic semantic discovery of tools for AI agents.
- **Why it matters**: This shifts AI agent architecture from relying on hardcoded JSON schemas or direct client-server handshakes to an "Enterprise" directory, making it vastly easier to scale and manage tool access across large organizations.
- **Key details**:
  - Acts as a centralized directory where MCP servers register their capabilities.
  - Returns only authorized, relevant tools matching the agent's runtime objectives.
  - Integrates with Kong’s MCP Server Generator to automate registry population from existing APIs.
- **Source**: [Kong Blog](https://konghq.com/blog/product-releases/kong-mcp-registry-tech-preview)

## Hacker News + X radar

**"100% of our code is written by AI"** — A discussion pushing back on the narrative that LLMs are autonomously writing entire codebases.
- **Why it matters**: It highlights the critical distinction between autonomous agents and human-prompted generation, reminding engineering teams not to conflate powerful autocomplete with complete software lifecycle autonomy.
- **Key details**:
  - The post argues that assigning agency to LLMs is misleading; they remain a medium requiring precise human prompting to function effectively.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46859695)

**Show HN: DeepSeek's mHCpaper into fivemins sci-fi story** — An experiment translating dense deep tech research papers into accessible sci-fi stories.
- **Why it matters**: Explores novel ways to bridge the comprehension gap in ML research, which could be useful for onboarding non-technical stakeholders to complex AI concepts.
- **Key details**:
  - Aims to build a curated digital "StoryLibrary" utilizing "emotional intelligence bridges" to explain research.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46860380)
  - **Link**: https://ei4aibooks.com/the-distributed-self/

## MLOps + Production

**Ask HN: Why dead code detection in Python is harder than most tools admit** — A developer details the inherent difficulties of static dead code analysis in Python and proposes a hybrid confidence-scoring approach.
- **Why it matters**: Python's dynamic nature makes maintaining lean, secure MLOps codebases difficult, often forcing platform teams to choose between missing unused code or suffering through excessive false positives.
- **Key details**:
  - Traditional AST parsing fails against dynamic dispatch, framework entrypoints (like FastAPI routes), and decorators.
  - The author suggests combining static analysis with runtime execution data (e.g., test coverage) to generate a confidence score.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46866141)

**DNS Mesh with eBPF** — An open-source controller that manages DNS allow and blocklist policies directly in Linux kernel space using eBPF/XDP.
- **Why it matters**: Offers a highly performant, kernel-level approach to managing cluster networking and security, which is critical for securing distributed ML training and inference pods.
- **Key details**:
  - Fully compatible with existing Kubernetes DNS mesh controllers.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46854726)

## 3D + Texture generation
*No 3D or texture generation updates found in inputs today.*

## Research & Ideas
*No specific research updates found in inputs today.*

## Tools & Releases

**Show HN: Axiomeer – An open marketplace for AI agents** — An open-source marketplace protocol that allows AI agents to dynamically shop for, evaluate, and execute APIs and models at runtime.
- **Why it matters**: While MCP standardizes connections, Axiomeer introduces a critical trust and routing layer, dynamically selecting tools based on cost, latency, and quality to prevent agent hallucinations.
- **Key details**:
  - Routing scores options by capability match (70%), latency (20%), and cost (10%).
  - Providers publish products via a 10-line JSON manifest.
  - Built with Python, FastAPI, SQLAlchemy, and supports local LLMs like Ollama.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46864642)
  - **Link**: https://github.com/ujjwalredd/Axiomeer

**Show HN: Official Kubernetes Operator for ClickHouse** — ClickHouse has released and officially supports a Kubernetes Operator for its analytical database.
- **Why it matters**: Streamlines the deployment of high-performance data warehouses on Kubernetes, a staple requirement for MLOps observability, telemetry, and massive-scale data ingestion.
- **Key details**:
  - Maintained directly by the ClickHouse team.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46857605)
  - **Link**: https://github.com/ClickHouse/clickhouse-operator

**Show HN: Zap-Operator – Run OWASP Zap Scans via Kubernetes CRDs** — A Kubernetes operator designed to run automated OWASP Zap security scans.
- **Why it matters**: Enables MLOps engineers to natively embed API security testing directly into their K8s deployment manifests, ensuring model endpoints are continuously audited for vulnerabilities.
- **Key details**:
  - Fully driven by Kubernetes Custom Resource Definitions (CRDs).
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46857805)
  - **Link**: https://github.com/NCCloud/zap-operator

## Worth a deeper read
**Axiomeer – An open marketplace for AI agents**
While the industry is rapidly adopting standard connection protocols like MCP (as seen in Kong's update today), connecting to tools is only half the battle. Axiomeer addresses the missing "trust layer" by evaluating which tool to use based on latency, cost, and deterministic evidence checks. For MLOps practitioners building autonomous agent architectures, this codebase offers a practical look at how to implement dynamic routing and hallucination-prevention over raw LLM outputs.
