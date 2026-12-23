# Learn and demonstrate the project

## 1. Start with the business problem

An enterprise customer asks a SaaS company for assurance about protecting its data. Your GRC role is to define what system and commitments matter, identify risks, document controls, obtain evidence, test it, and coordinate gaps. This lab exercises a small portion of that workflow.

Explain the difference: a risk is something that could go wrong; a control is the action that addresses it; evidence supports whether the action occurred; a test compares that evidence with defined expectations; a finding records an exception or evidence gap.

## 2. Follow one complete example

Open CONTROL_MATRIX.csv and find CTL-02. The risk is continued access after departure. The fictional policy requires removal within 24 hours. Open evidence_users.csv: U007 has a termination timestamp but remains enabled. Run the script. Find U007 in TEST_RESULTS.csv and CTL-02 in FINDINGS.csv. Trace the result back to its CSV row.

You should be able to explain why an enabled account is a concerning exception, who should act, what evidence would show closure, and why a later fix cannot erase the historical exception. Do not claim you actually disabled an account: this is a fixture.

## 3. Learn why a green check is limited

CTL-06 passes its logging rule. Ask what is still unknown: Are these all relevant systems? Did the logs remain enabled throughout the period? Was the alert test representative? Who received and investigated alerts? Were retention settings actually enforced? A passing export check does not resolve those questions.

Similarly, an approved security policy does not prove implementation. A tabletop invitation does not prove an exercise occurred. A vendor's website claim does not substitute for reviewing its actual report.

## 4. Practice three changes on a separate branch

1. Change U003's MFA field to true and rerun. Observe which finding disappears in the hypothetical revised snapshot. Preserve the baseline commit; this is a new scenario, not retroactive remediation.
2. Change a logging retention value from 90 to 89. Predict and explain the new exception before rerunning.
3. Remove a required column or empty a source file. The evaluator should stop with a data validation error. Explain why empty evidence must not produce a pass.

Restore your working copies after the exercise. Run the unit tests to confirm the baseline remains intact.

## 5. Understand the Vanta connection

Vanta's public documentation describes tests with evaluation logic and evidence for each resource. This project practices that pattern offline: controls map to evidence, each test exposes its rule, and each result links back to a resource. A real Vanta workflow would additionally involve authorized integrations, scope configuration, ownership, evidence review, and coordination with auditors.

Honest interview wording: "I built an offline SOC 2 readiness lab with synthetic evidence to practice control mapping, automated checks, and findings management. I studied Vanta's public evidence workflow, but I have not used a live Vanta tenant for this project."

## 6. Explain it in an interview

Use this only after you have run the project and can explain the rules:

**Situation:** I wanted practical experience assessing security controls for a SaaS environment.

**Task:** I scoped ten selected SOC 2-related controls and designed a reproducible readiness exercise.

**Action:** I mapped the controls, created synthetic evidence, implemented six Python checks, documented four manual workpapers, and separated observed exceptions from insufficient evidence.

**Result:** The baseline evaluates 22 resource observations, identifies six failed observations across five automated controls, and records three additional evidence gaps. It produces eight open findings with traceable source records. These are lab outcomes, not business impact or audit results.

Be ready to answer: Why these ten controls? Why these thresholds? How do you establish a complete population? What is the difference between a failed control check and insufficient evidence? What additional work would Type 2 operating-effectiveness testing require? Why does a vendor report create internal responsibilities rather than eliminate them?

## Suggested next iteration

Add a separate service-account review with owner, purpose, credential lifecycle, and privilege evidence. Then add an evidence-request tracker and a genuine review of a public sample assurance report that permits redistribution. Do not add fabricated Vanta screenshots or represent this exercise as client work.
