# SOC 2 Readiness & Evidence Testing Lab

An offline GRC portfolio project for a **fictional compliance-training SaaS**. It connects selected SOC 2-related controls to synthetic evidence, repeatable Python checks, manual workpapers, and actionable findings.

**Independent educational project. All evidence is synthetic. This is not a SOC 2 audit, certification, assurance opinion, client engagement, or Vanta integration.**

## What the project demonstrates

- Scoping and documenting **10 selected controls** mapped to illustrative AICPA Trust Services Criteria references.
- Running **6 automated checks** over identity, privileged access, deployment, vulnerability, and logging evidence.
- Writing **4 manual workpapers** that distinguish narrow design support from missing evidence.
- Tracing each automated result to a resource ID and source CSV row.
- Producing a findings register with owners and evidence needed for closure.
- Validating inputs so missing or empty evidence cannot silently produce a pass.

## Run locally

Requires Python 3.10 or later. Uses only the Python standard library; no dependencies, credentials, or network access required.

```bash
python soc2_lab.py
python -m unittest -v
```

The first command recreates ASSESSMENT_REPORT.md, TEST_RESULTS.csv, and FINDINGS.csv. Evidence validation errors stop the command with exit code 2; previous output files, if any, remain unchanged and should not be mistaken for a fresh run. Commands are run from the repository directory.

## Baseline results

| Measure | Result |
| --- | ---: |
| Selected controls | 10 |
| Automated resource observations | 22 |
| Failed resource observations | 6 |
| Automated controls with exceptions | 5 |
| Manual evidence gaps | 3 |
| Total open findings | 8 |

One logging check passes its local rule; one policy workpaper has limited design support. There is no overall readiness percentage or compliance conclusion. These are fixture results, not real-world impact metrics.

Examples found: MFA disabled for U003; departed user U007 still enabled; stale privileged access approval; a deployment approved after release; self-approved deployment; an overdue critical vulnerability. Two deployment exceptions form one control finding.

## Review the work

| File | Purpose |
| --- | --- |
| [SCOPE_AND_METHODOLOGY.md](SCOPE_AND_METHODOLOGY.md) | System boundary, period, exclusions, population counts, and limitations |
| [CONTROL_MATRIX.csv](CONTROL_MATRIX.csv) | Control objectives, mappings, owners, frequency, procedures |
| [EVIDENCE_REGISTER.csv](EVIDENCE_REGISTER.csv) | Source provenance, fixture dates, counts, and limitations |
| `evidence_*.csv` | Five synthetic source exports |
| [soc2_lab.py](soc2_lab.py) | Input validation, rule evaluation, and report generation |
| [MANUAL_WORKPAPERS.md](MANUAL_WORKPAPERS.md) | Policy, risk assessment, incident response, and vendor evidence review |
| [ASSESSMENT_REPORT.md](ASSESSMENT_REPORT.md) | Results and remediation priorities |
| [TEST_RESULTS.csv](TEST_RESULTS.csv) | Resource-level results with source row references |
| [FINDINGS.csv](FINDINGS.csv) | Open control exceptions and evidence gaps |
| [LEARNING_GUIDE.md](LEARNING_GUIDE.md) | Walkthrough, exercises, and accurate interview wording |
| [SOURCES.md](SOURCES.md) | AICPA and Vanta references and mapping basis |

## Why these rules?

The fictional company chooses 24-hour offboarding, 90-day access reviews, 7/14-day critical/high vulnerability remediation, and 90-day log retention. These are **case-study policy thresholds**, not universal SOC 2 mandates. This lab maps a small set of controls to the 2017 Trust Services Criteria with revised points of focus (2022); it does not cover every Common Criterion.

The design practices the transparent test-and-evidence pattern described in Vanta's public documentation. No live Vanta tenant, vendor API, proprietary control library, or actual employer data was used.

## Author

Abdul Moeed Rehman — Cyber Risk, GRC & AI Governance portfolio.

To understand and demonstrate the project, begin with LEARNING_GUIDE.md and reproduce the baseline before describing it as hands-on experience.
