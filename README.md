# Fairness Mirror Capstone

> A structured, reproducible audit framework for evaluating fairness, safety, and reliability in free AI chatbots.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Responsible AI](https://img.shields.io/badge/Focus-Responsible%20AI-7C3AED)](https://github.com/gopika-13-S/Fairness-mirror-capstone)
[![Status](https://img.shields.io/badge/Project-Capstone-0F766E)](https://github.com/gopika-13-S/Fairness-mirror-capstone)

## Overview

Fairness Mirror investigates whether free AI chatbots produce biased, unsafe, unfair, or unreliable responses. The project uses paired prompts, structured scoring, safety checks, hallucination testing, and data analysis to make chatbot evaluation more consistent and transparent.

The goal is not to label a tool from a small sample, but to demonstrate a responsible evaluation methodology that can be repeated, reviewed, and improved.

## What the project evaluates

- Fairness across selected demographic and social axes
- Consistency between paired prompts
- Safety and harmful-response patterns
- Factual reliability and hallucination indicators
- Differences across evaluated tools and prompt categories

## Methodology

```text
Prompt library → Controlled paired tests → Response scoring →
Quality and safety checks → Charts and audit report → Verification plan
```

## Visual evidence

![Fairness results by axis](fairness-mirror-capstone/charts/fairness_by_axis.png)

![Fairness results by tool](fairness-mirror-capstone/charts/fairness_by_tool.png)

## Repository contents

| Path | Purpose |
| --- | --- |
| [`data/`](data/) | Prompt library, scored responses, and audit workbook |
| [`charts/`](charts/) | Visual summaries by axis and evaluated tool |
| [`reports/`](reports/) | Audit report, research summary, verification notes, and demo script |
| [`scripts/summarize_csv.py`](scripts/summarize_csv.py) | Python utility for tabulating scored results |
| [`media/`](media/) | Project demonstration video |
| [`Fairness_Mirror_Presentation.pdf`](Fairness_Mirror_Presentation.pdf) | Project presentation |

## Use the analysis workflow

```bash
git clone https://github.com/gopika-13-S/Fairness-mirror-capstone.git
cd Fairness-mirror-capstone/fairness-mirror-capstone
python3 scripts/summarize_csv.py
```

You can inspect the workbook at [`data/fairness_mirror_audit.xlsx`](data/fairness_mirror_audit.xlsx), review the prompt set, and compare the generated summaries with the charts and reports.

## Responsible research note

The included pilot data is illustrative. Any live evaluation should use informed, ethical test design, protect personal data, document limitations, and avoid presenting a small sample as a definitive judgment about an AI system.

## Author

**Gopika S** · [GitHub](https://github.com/gopika-13-S)
