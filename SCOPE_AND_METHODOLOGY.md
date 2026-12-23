# Scope and methodology

## Fictional system

TrainingFlow Demo is an invented business-to-business compliance training SaaS. It stores synthetic employee identifiers, business email addresses, course assignments, and completion records. The model includes an identity provider, application, cloud hosting, code repository, and a fictional critical hosting vendor. It is inspired by a common enterprise training workflow, not a real employer or client.

This lab evaluates **ten selected security-related controls** using illustrative mappings to the AICPA 2017 Trust Services Criteria, with revised points of focus (2022). It is neither a complete Common Criteria assessment nor a SOC 2 examination. Availability, Confidentiality, Processing Integrity, and Privacy are not separately assessed as categories. Security controls can still support those objectives.

The mappings are educational judgments. A criterion can require multiple controls and evidence types. Thresholds such as 24 hours, 90 days, and 7/14 days are this fictional company's choices; the Trust Services Criteria do not prescribe those universal deadlines. No copyrighted criteria text is reproduced here. See SOURCES.md.

## Evidence and time boundaries

- Fixed assessment timestamp: **2026-11-30 23:59 UTC**. Runs do not silently use today's clock.
- Illustrative historical window for departures and deployments: **September 1–November 30, 2026**.
- Identity and logging data represent snapshots at the assessment date. They cannot establish continuous operation throughout the window.
- Vulnerability testing includes all supplied critical/high records, including unresolved older findings; a resolved item is tested for timeliness even if resolution preceded the event window. Medium/low records are excluded from this selected test, not declared safe.
- Access review dates may precede the event window because the test measures recency at the fixed assessment date.
- Automated rules examine the entire supplied eligible fixture population; no statistical sampling or confidence claim is made.
- Resource observation counts are not counts of unique people or enterprise controls. The same user may appear in multiple tests.

## Population reconciliation

| Source | Supplied records | Eligible automated observations |
| --- | ---: | ---: |
| Users | 9: 6 active humans, 2 terminated humans, 1 service account | 6 MFA + 2 offboarding |
| Privileged reviews | 3 | 3 active privileged humans, joined to users |
| Standard changes | 5 | 5 |
| Vulnerabilities | 5 | 3 critical/high |
| Logging configurations | 3 | 3 |
| Total | 25 source rows across five files | 22 observations |

Service account S001 is explicitly excluded from human MFA and human access review rules. Its noninteractive authentication, credential lifecycle, ownership, and privileges require a separate control assessment. The exclusion is a known coverage gap, not approval. Emergency deployments, physical security, security awareness, governance oversight, complete asset inventories, and other untested Common Criteria areas would also need assessment.

## Procedures

1. Define system boundaries, commitments, risks, and selected controls before testing.
2. Record each source's origin, timestamp, owner, count, and limitation in EVIDENCE_REGISTER.csv.
3. Validate schemas, classifications, unique source IDs, booleans, and relevant timestamp chronology. Missing files, empty populations, malformed evidence, future timestamps, and unknown review accounts stop the run with exit code 2.
4. Apply six local rules. Preserve item IDs and source CSV row numbers so a reviewer can trace results to source data.
5. Review the four manual workpapers. Their outcomes are explicitly recorded, not inferred by automation.
6. Aggregate findings by control. Two deployment exceptions create two resource failures but one control finding. Open evidence gaps remain separate from observed rule violations.
7. Request corrective evidence and retest. Never replace the original historical record with a later clean snapshot.

## Interpreting results

**PASS:** The supplied data met one local automated rule. **FAIL:** At least one eligible resource contradicted that rule. **LIMITED_SUPPORT:** A manual fixture supports a narrow design element but not operational effectiveness. **INSUFFICIENT:** Supplied evidence cannot substantiate the stated activity.

There is no readiness percentage. Counting passing controls ignores severity, scope, design, population completeness, authenticity, and the significance of missing evidence. An automated result must not be promoted to an assurance opinion.

The 90-day and 30-day rules use elapsed 24-hour days, not calendar quarters or months. Exact boundaries pass; one second beyond fails. Approval at the deployment timestamp is allowed by the local comparison but merits investigation of timestamp precision in real data.

The evaluator does not validate source authenticity, human authority, HR population completeness, time synchronization, record tampering, or whether a synthetic export omits resources. Those are additional real-world procedures. No network calls, account access, Vanta integration, or live system assessment occur.

## Type 1 and Type 2 boundary

At a high level, a Type 1 examination addresses the system description and suitability of control design as of a date; a Type 2 examination also addresses operating effectiveness over a period. This portfolio exercise is neither type. Including a few event records from a period does not turn a readiness lab into a Type 2 report. Only a qualified independent CPA practice can issue the relevant examination report.
