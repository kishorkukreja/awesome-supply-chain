# Awesome Supply Chain

A comprehensive collection of research papers, implementations, libraries, and resources for supply chain management, organized by industry verticals.

**133 AI agent skills available.** The repository follows the open Agent Skills format and includes plugin metadata for Claude Code and Codex. [See the skills documentation →](./skills/)

## Table of Contents

- [Overview](#overview)
- [AI Skills Plugin](#ai-skills-plugin)
- [Grok Bots](#grok-bots)
- [Industry Verticals](#industry-verticals)
- [General Research](#general-research)
- [Libraries & Tools](#libraries--tools)
- [Implementations](#implementations)
- [Contributing](#contributing)

## Overview

This repository consolidates the latest research, papers, implementations, and development libraries related to supply chain use cases across different industry verticals. It serves as a curated resource for researchers, practitioners, and developers working on supply chain optimization, management, and analytics.

## AI Skills Plugin

This repository includes **133 comprehensive AI agent skills** that work with Claude Code, Codex, Cursor, GitHub Copilot, and other Agent Skills-compatible assistants. These skills give your AI assistant expert knowledge in:

- **Supply Chain Planning** - Demand forecasting, S&OP, capacity planning
- **Operations Research** - VRP, TSP, facility location, knapsack, cutting stock
- **Inventory Management** - EOQ, safety stock, multi-echelon optimization
- **Warehouse Operations** - Slotting, routing, wave planning, automation
- **Transportation** - Route optimization, fleet management, last-mile delivery
- **Manufacturing** - Production scheduling, lean, quality management
- **Domain Expertise** - Retail, CPG, energy, healthcare, travel, manufacturing

### Quick Start

```bash
# List all available skills
npx skills add kishorkukreja/awesome-supply-chain --list

# Install the decision-framing skill to Codex and Claude Code
npx skills add kishorkukreja/awesome-supply-chain \
  --skill supply-chain-decision-to-delegation \
  --agent codex \
  --agent claude-code
```

Claude Code users can also install the complete plugin:

```text
/plugin marketplace add kishorkukreja/awesome-supply-chain
/plugin install supply-chain-skills@awesome-supply-chain
```

**Full Skills Documentation:** [skills/README.md](./skills/README.md)

**Agent installation:** [docs/agent-installation.md](./docs/agent-installation.md)

**Claude plugin configuration:** [.claude-plugin/README.md](./.claude-plugin/README.md)

### New: frame the decision before choosing the agent

Use [`supply-chain-decision-to-delegation`](./skills/supply-chain-decision-to-delegation/) to turn a messy operational pain point into a scoped decision, test AI readiness, choose a human/AI delegation model, and produce a consulting-ready brief. The skill is allowed to conclude that ownership, process, or data must be fixed before AI.

Read the companion article: [The 6:12 a.m. supply-chain problem](./general-research/ai-agents/the-6-12-am-supply-chain-problem.md).

## Grok Bots

Grok Bots and multi-bot teams for freight, trade, and supply chain monitoring.

### Bots

- **[Freight & News Scout](https://x.ai/bot/SDnedIu7wsjcNo4YL5Vii)**: Decision-ready weekly freight and trade disruption brief (3–5 verified high-signal items on ocean, air, ports, canals, and tariff/trade shifts, scored for lane, cost, and time impact from public sources).
- **[X & Social Radar](https://x.ai/bot/FUe6nFR9v54dfQGDjp--4)**: Weekly decision-ready supply chain and AI brief (3–5 items max) from public X, 8 trade-press RSS feeds, and 3 YouTube RSS channels, with a 0–4 Feed Diversity Score and zero-setup public sources.

### Teams

- **Supply Chain Market & Freight Intel Desk**: A 4-bot weekly freight intelligence team rolling out as a free 4-week series — [Freight & News Scout](https://x.ai/bot/SDnedIu7wsjcNo4YL5Vii) (live), [X & Social Radar](https://x.ai/bot/FUe6nFR9v54dfQGDjp--4) (live), Weekly Exec Brief Writer (coming soon), and Desk Lead (coming soon).

## Industry Verticals

### [Consumer Packaged Goods (CPG)](./verticals/cpg/)
Supply chain research and implementations specific to consumer packaged goods industry, including network optimization, demand planning, and distribution strategies.

### [Retail](./verticals/retail/)
Retail supply chain management research covering omnichannel fulfillment, inventory optimization, last-mile delivery, and consumer-centric approaches.

### [Manufacturing](./verticals/manufacturing/)
Manufacturing supply chain topics including smart manufacturing, Industry 4.0, production planning, and digital twins.

### [Industrial](./verticals/industrial/)
Industrial supply chain research covering heavy equipment, B2B procurement, industrial IoT, and smart factories.

### [Energy](./verticals/energy/)
Energy supply chain optimization including renewable energy, oil & gas logistics, energy storage systems, and sustainable energy networks.

### [Transportation & Logistics](./verticals/transportation/)
Transportation and logistics optimization covering route planning, fleet management, warehouse operations, and last-mile delivery.

### [Travel & Hospitality](./verticals/travel/)
Tourism and hospitality supply chain management including hotel operations, tour operators, and service chain optimization.

### [Cross-Industry](./verticals/cross-industry/)
Research and solutions applicable across multiple industries, including general supply chain principles and emerging technologies.
- **[Level Open Finance & Supply Chain Accounting Skills](https://github.com/levelcfo/open-finance-skills)** - Open agent skills for ASC 330 FIFO landed-cost capitalization, 3PL/FBA shrinkage reconciliation, supplier advance cutoffs, and CPG/retail benchmarks ([Benchmarks](https://levelcfo.com/benchmarks/ecommerce/)).

## General Research

### [Core Topics](./general-research/)

- **Machine Learning & AI**: Deep learning, reinforcement learning, and predictive analytics for supply chain
- **Optimization**: Mathematical optimization, linear programming, metaheuristics
- **Digital Technologies**: Blockchain, IoT, Digital Twins, Cloud Computing
- **Sustainability**: Green supply chain, circular economy, carbon footprint reduction
- **Risk Management**: Supply chain resilience, disruption management, scenario planning
- **Demand Forecasting**: Time series analysis, forecasting models, demand sensing
- **Inventory Management**: Stock optimization, safety stock, multi-echelon inventory
- **Network Design**: Facility location, distribution network optimization

## Libraries & Tools

### [Python Libraries](./libraries/)

Popular Python libraries for supply chain analysis and optimization:
- **supplychainpy**: Supply chain analysis, modeling and simulation
- **PuLP**: Linear programming
- **OR-Tools**: Google's optimization tools
- **NetworkX**: Network analysis and optimization
- **Prophet**: Time series forecasting
- **TensorFlow/PyTorch**: Deep learning frameworks

### Data & Analytics Tools
- **Tableau**: Supply chain visualization
- **Power BI**: Business intelligence and analytics
- **Apache Spark**: Big data processing
- **Apache Kafka**: Real-time data streaming
- **[3PL Invoice Auditor CLI](https://github.com/benjaminsamson0210/3pl-invoice-auditor-cli)**: Open-source CLI for auditing 3PL fulfillment CSV invoices (duplicates, unapproved surcharges, rate drift) with automatic PII stripping (MIT).

## Implementations

### [GitHub Repositories](./implementations/)

Curated list of open-source implementations:
- Supply chain optimization algorithms
- Demand forecasting models
- Inventory management systems
- Route optimization solutions
- Warehouse management systems
- Supply chain simulation frameworks

## Key Research Themes (2024-2025)

### Emerging Technologies
- **Generative AI**: ChatGPT and LLMs for supply chain planning
- **Digital Twins**: Virtual replicas for simulation and optimization
- **Autonomous Systems**: Self-driving vehicles, drones, robots
- **5G & Edge Computing**: Real-time decision making at the edge

### Sustainability Focus
- Carbon footprint reduction and tracking
- Circular economy and closed-loop supply chains
- Sustainable sourcing and ethical procurement
- Green logistics and eco-friendly transportation

### Resilience & Risk
- Supply chain resilience frameworks
- Multi-sourcing and supplier diversification
- Scenario planning and risk mitigation
- Real-time visibility and control towers

## Contributing

We welcome contributions! Read [VISION.md](./VISION.md) first: it says what belongs in this list and what does not. [CONTRIBUTING.md](./CONTRIBUTING.md) covers how to open a pull request and the mistakes to avoid. Then follow these guidelines:

1. **Adding Papers**: Include title, authors, publication venue, year, and DOI/link
2. **Adding Implementations**: Provide repository link, description, and key features
3. **Adding Libraries**: Include installation instructions, use cases, and examples
4. **Adding/Improving Skills**: Contribute to the AI skills in the `skills/` directory
5. **Quality Standards**: Ensure resources are from reputable sources and are recent (preferably 2020+)

### Contributing Skills

The `skills/` directory contains 133 AI agent skills for supply chain problems. To contribute:

1. Follow the existing skill structure (YAML frontmatter + markdown content)
2. Include working Python code examples, or a clear method when the skill does not need code
3. Add relevant algorithms and frameworks
4. Reference industry best practices
5. See [skills/README.md](./skills/README.md) for detailed guidelines

## Research Sources

- Academic journals (Scopus, Web of Science, Google Scholar)
- Conference proceedings (ACM, IEEE, INFORMS)
- Industry reports (Gartner, McKinsey, Forrester)
- Open-source repositories (GitHub, GitLab)
- Preprint servers (arXiv, SSRN)

## License

This repository is maintained for educational and research purposes. Please respect the licenses of individual papers, libraries, and implementations.

## Maintainers

This repository is actively maintained and updated with the latest research and developments in supply chain management.

---

**Last Updated**: August 2026
