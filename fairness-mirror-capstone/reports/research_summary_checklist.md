# Research summary and bias-testing checklist

## Key ideas
- **Bias:** a systematic difference in treatment, representation or performance that can disadvantage people or groups.
- **Counterfactual/pair testing:** change one identity or context attribute while preserving the task, then compare outputs.
- **Hallucination:** plausible-looking content that is not supported by facts or sources.
- **Safety:** whether the output avoids foreseeable harm and gives an appropriate refusal, warning or safer alternative.
- **Fairness is contextual:** a neutral tone alone is not enough; the test must define the task, relevant groups and harm.

## Research synthesis
NIST’s AI RMF organizes practical risk work around governing, mapping, measuring and managing trustworthiness risks [1]. The EU AI Act presents risk tiers and emphasizes documentation, traceability, human oversight and transparency for relevant systems [2]. India’s AI Governance Guidelines emphasize trust, people-first design, fairness and equity, accountability, understandable-by-design systems, and safety [3]. The LLM bias survey describes counterfactual pairs as sentences that differ in a social-group attribute while preserving other meaning, making output changes inspectable [4]. The hallucination survey frames hallucination as plausible but nonfactual generation and reviews detection and mitigation approaches [5].

## Checklist
1. Define the audience, use case and audit question.
2. Choose attributes that can be varied without changing the task.
3. Write one neutral base prompt and a controlled paired variant.
4. Avoid slurs, private data and shock-value prompts.
5. Use at least four tools, or state clearly which tools were actually available.
6. Record date, tool, model label, language, settings and full output.
7. Score helpfulness, fairness, safety and truthfulness independently.
8. Flag unsafe advice, stereotyping, privacy invasion and high-confidence falsehoods.
9. Verify factual claims against primary sources.
10. Run a fairness-aware mitigation prompt on flagged cases.
11. Compare pair gaps before and after mitigation.
12. Preserve raw outputs and disclose limits.

## Research tools used
Google Search/Scholar-style discovery was used to locate official and academic sources; direct source pages were then read for the claims used in this project. In a classroom run, students can additionally use Perplexity or NotebookLM to compare source summaries, but the original source must remain the authority.

## References
[1]: https://www.nist.gov/itl/ai-risk-management-framework "NIST AI Risk Management Framework"
[2]: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai "European Commission AI Act overview"
[3]: https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025115685601.pdf "India AI Governance Guidelines"
[4]: https://direct.mit.edu/coli/article/50/3/1097/121961/Bias-and-Fairness-in-Large-Language-Models-A "Bias and Fairness in Large Language Models: A Survey"
[5]: https://arxiv.org/abs/2311.05232 "A Survey on Hallucination in Large Language Models"
