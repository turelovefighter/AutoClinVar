# AutoClinVar

**Multi-Agent Collaborative Automated Genomic Variant Pathogenicity Analysis System**
（多 Agent 协作的基因组变异致病性自动化分析系统）

## Overview

AutoClinVar is an automated variant interpretation system based on a multi-agent architecture. Following the ACMG/AMP guidelines, it performs pathogenicity classification on NGS-detected variants through long-chain reasoning (15+ steps). The system comprises 5 specialized agents:

- **Dispatcher Agent** — Task scheduling and coordination
- **Annotator Agent** — Gene annotation (ANNOVAR simulation)
- **Retriever Agent** — Parallel database queries (gnomAD, ClinVar, REVEL)
- **Reasoner Agent** — ACMG long-chain reasoning engine
- **Reporter Agent** — Structured report generation

## Quick Start

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Demo

```bash
python tests/simulate_pipeline.py
```

### Run Unit Tests

```bash
python -m unittest tests.test_reasoner
```

## Project Structure

```
AutoClinVar/
├── agents/
│   ├── __init__.py          # Module exports
│   ├── dispatcher.py        # Dispatcher Agent
│   ├── annotator.py         # Annotator Agent (ANNOVAR simulation)
│   ├── retriever.py         # Retriever Agent (gnomAD/ClinVar/REVEL simulation)
│   ├── reasoner.py          # Reasoner Agent (ACMG long-chain reasoning)
│   └── reporter.py          # Reporter Agent
├── data/
│   └── sample_variants.csv  # Sample variant data
├── tests/
│   ├── test_reasoner.py     # Unit tests
│   └── simulate_pipeline.py # Full pipeline demo
├── requirements.txt
├── LICENSE
└── README.md
```

## Core Features

- **Long-Chain Reasoning**: Each variant undergoes 15+ logical steps including functional impact, population frequency, database evidence, functional predictions, etc., with weighted scoring.
- **Multi-Agent Collaboration**: Parallel retrieval from external APIs via `ThreadPoolExecutor` for improved efficiency.
- **ACMG/AMP Compatible**: Implements common evidence codes including PVS1, PS3, PM2, PP5, BA1, BS1, BP4, etc.
- **Extensible**: Easy to add new evidence rules or integrate additional databases.

## ACMG Reasoning Pipeline

The Reasoner Agent implements a 15+ step evidence collection and scoring pipeline:

| Step | Evidence Type | Criteria |
|------|--------------|----------|
| 1 | PVS1 (Very Strong) | Frameshift / stop-gained variants |
| 2 | PM2 / BA1 / BS1 | gnomAD population frequency thresholds |
| 3 | PP5 / BP6 | ClinVar submission consensus |
| 4 | PS3 / PP3 / BP4 | REVEL functional prediction scores |
| 5 | PP1 / BS4 | Co-segregation / family data |
| 6 | PM4 / BP3 | Variant type specific rules |
| 7-15 | Weighted integration | Aggregate scoring and classification |

## Classification Rules

| Total Score | Classification |
|-------------|---------------|
| >= 4 | Pathogenic |
| >= 2 | Likely Pathogenic |
| <= -4 | Benign |
| <= -2 | Likely Benign |
| else | Uncertain Significance |

## Example Output

```
==================================================
AutoClinVar 报告 - 2025-05-14T10:30:00
共分析 4 个变异
分类统计:
  Pathogenic: 1
  Likely Pathogenic: 1
  Uncertain Significance: 1
  Benign: 0
  Likely Benign: 0
详细列表:
  BRCA1:c.5266dupC - Pathogenic (置信度 0.98)
  TP53:c.524G>A - Likely Pathogenic (置信度 0.85)
  CFTR:c.1521_1523delCTT - Pathogenic (置信度 0.96)
  Unknown:c.1T>C - Uncertain Significance (置信度 0.5)
==================================================
```

## Real-World Integration

- **Annotation**: Replace `AnnotatorAgent` with real ANNOVAR or SnpEff subprocess calls.
- **Retrieval**: Modify `RetrieverAgent` to use `requests` for gnomAD REST API, ClinVar API (API key required).
- **Reasoning**: Update weights and rules based on the latest ACMG/AMP guidelines.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
