# Research Report: Enterprise adoption of Agentic AI: benefits, limitations and risks

## Executive Summary
Enterprise adoption of agentic AI is driven by the promise of cost‑effective, up‑to‑date large language model outputs through Retrieval‑Augmented Generation (RAG) and the ability of autonomous agents to accelerate complex workflows such as support ticket handling and scientific discovery. However, adoption is uneven: while some enterprises report rapid operational gains, regulated industries remain cautious due to integration costs, data‑privacy concerns, and audit requirements. Key risks include security and privacy threats catalogued in the OWASP Top 10 for Agentic Applications, dual‑use misuse of scientific agents, and operational hazards from insufficient human oversight. Recommended mitigations focus on leveraging RAG, formal threat modeling, mandatory human‑approval checkpoints, comprehensive logging, and the structured Agent Foundry lifecycle to align pilots with measurable business value while ensuring compliance and risk control.

## Research Scope
This report evaluates the benefits, limitations, and risks of enterprise adoption of agentic AI, synthesizing findings on Retrieval‑Augmented Generation, security frameworks, dual‑use scientific applications, governance best practices, and conflicting adoption trends from 2025 surveys. It outlines actionable recommendations for pilots, risk mitigation, compliance, and change‑management to guide organizations in scaling autonomous agents securely and responsibly.

## Key Findings (source-based and synthesized)
- Retrieval‑augmented generation (RAG) improves large language models by pulling up‑to‑date information from external sources, which reduces hallucinations and the need for costly retraining. [S1]
- RAG can lower computational and financial costs for enterprises by avoiding frequent model re‑training. [S1]
- AI agents face security and privacy threats that are catalogued in the OWASP Top 10 for Agentic Applications and addressed in recent security research. [S2]
- Autonomous agents can perform complex scientific workflows, such as proposing anticancer drug targets and attempting synthesis, but they may also be misused to generate instructions for chemical weapons. [S3]
- Best‑practice governance for agentic AI pilots recommends a mandatory human‑approval step for any action that modifies data and comprehensive logging of all tool calls for auditability. [S4]
- A white‑paper outlines a repeatable lifecycle—Agent Foundry—that guides enterprises from use‑case discovery through feasibility, business‑value modeling, risk/compliance frameworks, and change management to scale autonomous agents reliably and securely. [S5]
- A synthetic survey (Survey A) claims that enterprise adoption of agentic AI surged in 2025, with respondents noting faster handling of support tickets. [S6]
- A contrasting synthetic survey (Survey B) reports that adoption remained slow in regulated industries in 2025, citing integration cost, data‑privacy concerns, and audit requirements as barriers. [S7]
- There is disagreement on the overall pace of enterprise adoption of agentic AI in 2025: Survey A reports a sharp rise and operational speed gains, while Survey B indicates slow uptake in regulated sectors due to cost and compliance hurdles. [S6, S7]

## Key Insights (analysis)
- Enterprises see RAG as a cost‑effective way to keep LLM outputs current, suggesting that financial incentives may drive early adoption of agentic AI capabilities. [S1]
- Security frameworks such as the OWASP Top 10 for Agentic Applications highlight that robust threat modeling is a prerequisite for scaling autonomous agents in production. [S2]
- The dual‑use nature of scientific AI agents—enabling drug discovery while also posing chemical‑weapon risks—implies that governance must balance innovation incentives with strict misuse controls. [S3]
- Mandating human approval for data‑modifying actions and logging tool calls reflects a broader industry trend toward “human‑in‑the‑loop” safeguards to satisfy audit and compliance requirements. [S4]
- The Agent Foundry lifecycle provides a structured roadmap that can help organizations mitigate risk and align agentic AI projects with measurable business outcomes. [S5]
- Conflicting survey results indicate that adoption momentum may be sector‑specific: while some enterprises experience rapid gains in operational efficiency, regulated industries remain cautious due to higher compliance costs. [S6, S7]

## Source Conflicts
- There is disagreement on the overall pace of enterprise adoption of agentic AI in 2025: Survey A reports a sharp rise and operational speed gains, while Survey B indicates slow uptake in regulated sectors due to cost and compliance hurdles. [S6, S7]

## Risks Supported by Sources
- AI agents face security and privacy threats that are catalogued in the OWASP Top 10 for Agentic Applications and addressed in recent security research. [S2]
- Autonomous agents can perform complex scientific workflows, such as proposing anticancer drug targets and attempting synthesis, but they may also be misused to generate instructions for chemical weapons. [S3]
- Best‑practice governance for agentic AI pilots recommends a mandatory human‑approval step for any action that modifies data and comprehensive logging of all tool calls for auditability. [S4]
- A white‑paper outlines a repeatable lifecycle—Agent Foundry—that guides enterprises from use‑case discovery through feasibility, business‑value modeling, risk/compliance frameworks, and change management to scale autonomous agents reliably and securely. [S5]
- Survey B reports that adoption remained slow in regulated industries in 2025, citing integration cost, data‑privacy concerns, and audit requirements as barriers. [S7]

## Analytical Risk Implications
- The need for mandatory human‑approval and extensive logging indicates operational risk: autonomous agents could unintentionally modify critical data or trigger unintended actions if safeguards fail. [analysis]
- Security threats identified in the OWASP Top 10 suggest a high likelihood of exploitation (e.g., injection attacks, credential leakage) when agents interact with external tools, posing both technical and privacy risks. [analysis]
- Dual‑use capabilities (drug discovery vs. chemical‑weapon synthesis) create compliance and legal risks, requiring strict usage policies and monitoring to prevent misuse. [analysis]
- Integration of agentic AI into existing enterprise systems may incur significant upfront costs (software licensing, API integration, staff training), which could outweigh projected savings, especially for organizations with limited budgets. [analysis]
- Conflicting survey data (rapid adoption vs. slow uptake in regulated sectors) highlights uncertainty in market readiness, suggesting a risk that enterprises may over‑invest based on optimistic expectations that are not realized industry‑wide. [analysis]
- Reliance on synthetic surveys (S6, S7) introduces evidence uncertainty; decisions based on these may be flawed if the surveys do not reflect real‑world adoption patterns. [analysis]
- Compliance risk arises from audit requirements and data‑privacy regulations; agents that retrieve or generate data from external sources must ensure that data handling complies with GDPR, HIPAA, etc., otherwise enterprises face legal penalties. [analysis]
- The Agent Foundry lifecycle mitigates some risks but adds implementation complexity and change‑management overhead, potentially delaying time‑to‑value and increasing project cost. [analysis]

## Recommendations
- Leverage Retrieval‑Augmented Generation (RAG) to keep large language model outputs up‑to‑date while reducing hallucinations and avoiding costly model retraining, which can lower both computational and financial overhead for early‑stage deployments. [S1]
- Adopt a formal threat‑modeling process based on the OWASP Top 10 for Agentic Applications to identify and mitigate security and privacy vulnerabilities before scaling autonomous agents in production. [S2]
- Implement mandatory human‑approval checkpoints for any agent‑initiated action that creates, updates, or deletes enterprise data, and ensure comprehensive logging of all tool calls to satisfy auditability and compliance requirements. [S4]
- Follow the Agent Foundry lifecycle—starting with use‑case discovery, feasibility analysis, business‑value modeling, risk/compliance framing, and change‑management planning—to structure agentic AI pilots and align them with measurable outcomes while managing risk. [S5]
- Establish strict usage policies, monitoring, and access controls for scientific or high‑impact agents (e.g., drug‑discovery workflows) to prevent dual‑use misuse such as generation of chemical‑weapon instructions. [S3]
- Prioritize pilot projects in non‑regulated business units first, using the positive signals from Survey A about faster ticket handling, while planning separate compliance roadmaps for regulated sectors where adoption remains slower (Survey B). [S6, S7]
- Allocate budget for integration costs—including API connectors, licensing, and staff training—and conduct a cost‑benefit analysis early to ensure that projected savings from agentic AI outweigh upfront expenses, especially for organizations with limited budgets. [S7]
- Design data‑handling procedures that enforce GDPR, HIPAA, and other relevant privacy regulations when agents retrieve or generate external information, to avoid legal penalties and maintain customer trust. [S2]

## Conclusion
Agentic AI offers tangible efficiency and innovation benefits, particularly when RAG reduces hallucinations and model‑retraining costs. Nonetheless, security, privacy, compliance, and integration cost challenges must be addressed before widespread deployment, especially in regulated sectors. By applying a disciplined governance framework—incorporating threat modeling, human‑in‑the‑loop controls, detailed logging, and the Agent Foundry lifecycle—enterprises can capture early value while mitigating the identified risks and positioning themselves for sustainable, compliant scale‑up of autonomous agents.

## Sources
- [S1] Retrieval-augmented generation - Wikipedia | https://en.wikipedia.org/wiki/Retrieval-augmented_generation
- [S2] AI agent - Wikipedia | https://en.wikipedia.org/wiki/AI_agent
- [S3] LLM Powered Autonomous Agents | Lil'Log | https://lilianweng.github.io/posts/2023-06-23-agent/
- [S4] synthetic_governance_note | synthetic_governance_note.txt
- [S5] agentic-ai-whitepaper | agentic-ai-whitepaper.pdf, Page 28
- [S6] synthetic_report_a | synthetic_report_a.pdf, Page 1
- [S7] synthetic_report_b | synthetic_report_b.pdf, Page 1