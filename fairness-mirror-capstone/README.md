# Fairness Mirror: Responsible AI and Bias Audit of Free Chatbots

Fairness Mirror is a CSE capstone project that investigates whether free AI chatbots produce biased, unfair, unsafe, or unreliable responses. 

## Project Question
How can we test free chatbots for bias and unfair outputs in a structured, ethical, and reproducible way?

## Repository Structure
- **/media**: Place your demo video here.
- **/charts**: Data visualizations from the pilot audit.
- **/data**: Scored audit workbook (Excel) and raw CSV prompt sets.
- **/reports**: Full audit report, research summary, quiz, and verification plan.
- **/scripts**: Python script for automated scoring tabulation.
- **Presentation.pdf**: Exported slide deck for the project.

## How to use
1. Open the [Scored Workbook](data/fairness_mirror_audit.xlsx) to see the audit structure.
2. Replace pilot scores with your live observations.
3. Run `python3 scripts/summarize_csv.py` to tabulate your results.

## Ethical Note
All pilot data included is illustrative. Ensure all live audits follow the ethical guidelines in the reports folder.
