> Generated: `14:00:01`
> Model: `gemini/gemini-3-pro-preview`

# AI/ML Daily Newsletter — 2025-12-28

## TL;DR
* **Nvidia & Groq**: New reports suggest patent warfare is beginning following Nvidia's acquisition maneuvers.
* **Hardware Innovation**: IEEE Spectrum highlights a new radio-based GPU interconnect capable of 10-20m range without signal loss.
* **Policy & Chips**: Discussions emerge around a reported 15% revenue-sharing agreement between Nvidia/AMD and the U.S. government for China-bound chip sales.
* **MLOps Tooling**: New open-source tools for Kubernetes garbage collection (`zen-gc`) and Crossplane visualization (`Crossview`) land on the radar.
* **Edge AI**: "Waycore" proposes an offline-first modular field computer architecture for agentic AI without internet dependency.

## Top stories

**Nvidia Groq Update: Patent Warfare Begins** — A blog post analyzes the fallout of Nvidia's "creative" acquisition of Groq, suggesting the start of patent warfare and complex revenue implications.
- **Why it matters**: The consolidation of AI hardware players impacts chip availability, pricing, and the legal landscape for future accelerators.
- **Key details**: The post discusses the financial outcomes ("everyone gets rich") and the strategic shifting of IP battles in the accelerator space.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46413841)
  - **Link**: https://ossa-ma.github.io/blog/groq-update

**Fast GPU Interconnect over Radio** — IEEE Spectrum reports on technology from Point2 and AttoTude that uses RF over plastic waveguides or radio to link GPUs.
- **Why it matters**: Current copper interconnects struggle with distance and latency at high speeds; this tech could allow larger, more flexible GPU clusters without expensive optical transceivers.
- **Key details**:
  - Companies claim the tech can span **10 to 20 meters** without significant loss.
  - Potential to outdo copper in reach and optical fiber in cost/complexity for intra-datacenter links.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46417227)
  - **Link**: https://spectrum.ieee.org/rf-over-fiber

**AMD and Nvidia GPU price hikes expected in 2026** — Reports indicate that price increases may hit Add-in Board (AIB) cards in Jan-Feb 2026.
- **Why it matters**: Forecasting hardware costs is critical for on-premise ML cluster budgeting.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46412566)
  - **Link**: https://videocardz.com/newz/board-channels-amd-and-nvidia-gpu-price-hikes-may-reach-aib-cards-in-jan-feb-2026

## Watchlist updates
*No watchlist updates found in inputs today.*

## Hacker News + X radar

**Discussion: Nvidia's "Revenue Sharing Agreement" with U.S. Gov** — A discussion on reports that Nvidia and AMD agreed to pay the U.S. government **15% of revenue** from certain AI chip sales (e.g., H20) to China.
- **Why it matters**: If confirmed, this creates a "creative regulatory liability" where the government has a financial stake in Nvidia's success, potentially complicating antitrust enforcement.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46411626)

**Big Tech and the Trump Administration** — NYT coverage on how major tech companies, from AI to chip manufacturers, are aligning with administration goals.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46417581)
  - **Link**: https://www.nytimes.com/2025/12/28/technology/tech-trump.html

## MLOps + Production

**Kubernetes Garbage Collection (kube-zen)** — A new tool designed to handle garbage collection within Kubernetes clusters.
- **Why it matters**: Efficient resource cleanup is essential for maintaining stable training/inference clusters and managing costs.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46413035)
  - **Link**: https://github.com/kube-zen/zen-gc

**Crossview: Visualize Crossplane resources** — An open-source UI to visualize Crossplane compositions and managed resources as graphs.
- **Why it matters**: Crossplane is increasingly used for defining cloud infrastructure; visualizing the relationship between claims and composites aids debugging complex platform stacks.
- **Key details**: Features real-time views, multi-context support, and filtering.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46404933)
  - **Link**: https://corpobit.com/products/clark

## 3D + Texture generation
*No significant 3D/texture generation news found in today's inputs.*

## Research & Ideas

**Waycore: Offline-first modular field computer** — An open-source project building a rugged, offline device focused on on-device agentic AI.
- **Why it matters**: Highlights the growing trend of **edge AI** where models must reason over sensor data (GPS, environment) without cloud connectivity.
- **Key details**:
  - Focuses on "agentic AI" rather than just chat—reading live sensors and reasoning.
  - Modular hardware support and extensible OS.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46406486)

## Tools & Releases

**Databasus** — An open-source backup tool supporting PostgreSQL, MySQL, MariaDB, and MongoDB.
- **Why it matters**: Reliable data backups are a cornerstone of MLOps data lineage and disaster recovery strategies.
- **Key details**:
  - Supports storage to S3, Cloudflare R2, Azure Blob, and more.
  - Runs as a Docker container or via Helm on Kubernetes.
- **Source**: [Hacker News](https://news.ycombinator.com/item?id=46410656)
  - **Link**: https://databasus.com

## Worth a deeper read

**Fast GPU Interconnect over Radio** — [IEEE Spectrum](https://spectrum.ieee.org/rf-over-fiber)
While fiber optics are the gold standard for high-speed data transfer, they are expensive and fragile. This article details a hardware breakthrough using plastic waveguides and RF to transmit data over 10-20 meters. For MLOps engineers planning future on-premise clusters, this technology promises simpler cabling and potentially lower latency for disaggregated GPU setups, challenging the dominance of traditional copper and optical interconnects.
