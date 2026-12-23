# SOC 2 Readiness Exercise — Results

**SYNTHETIC CASE STUDY. No client work, audit opinion, certification, or assurance.**

Assessment date: 2026-11-30 23:59 UTC. Historical event window: 2026-09-01 through assessment date.

10 selected controls; 22 automated resource observations; 6 failed observations; 8 open findings.

| Local test outcome | Controls |
| --- | ---: |
| PASS | 1 |
| FAIL | 5 |
| LIMITED_SUPPORT | 1 |
| INSUFFICIENT | 3 |

A PASS means only that the stated local rule matched the supplied fixtures. It does not establish SOC 2 compliance, evidence authenticity, population completeness, or sustained operating effectiveness.

| Control | Mapping | Outcome | Observations | Failures |
| --- | --- | --- | ---: | ---: |
| CTL-01 Human MFA coverage | CC6.1 | FAIL | 6 | 1 |
| CTL-02 Timely termination access removal | CC6.2 | FAIL | 2 | 1 |
| CTL-03 Privileged human access review | CC6.3 | FAIL | 3 | 1 |
| CTL-04 Controlled standard deployment | CC8.1 | FAIL | 5 | 2 |
| CTL-05 Priority vulnerability remediation | CC7.1 | FAIL | 3 | 1 |
| CTL-06 Logging and alert delivery | CC7.2 | PASS | 3 | 0 |
| CTL-07 Policy ownership and approval | CC5.3 | LIMITED_SUPPORT | 0 | 0 |
| CTL-08 Risk assessment approval | CC3.2 | INSUFFICIENT | 0 | 0 |
| CTL-09 Incident response exercise | CC7.4 | INSUFFICIENT | 0 | 0 |
| CTL-10 Critical vendor review | CC9.2 | INSUFFICIENT | 0 | 0 |

## Remediation decisions

1. Prioritize F-02: disable the terminated account and investigate activity after departure.
2. Address MFA, stale privileged approval, deployment approval, and overdue vulnerability exceptions. Preserve original evidence and record new corrective evidence separately.
3. Obtain the missing risk approval, incident exercise records, and vendor review analysis. Evidence gaps are not proof that the underlying activity never occurred.
4. Retest after corrective evidence is available. Historical exceptions remain in the original assessment period; a later fix cannot retroactively make that period clean.

Target dates and severity should be assigned with control owners after impact assessment; this lab does not invent approved commitments.

## Limitations

Only ten selected controls were assessed. Multiple Common Criteria areas are untested. Five CSV sources are synthetic exports; there are no live integrations. Manual workpapers describe limited design support or missing evidence. They are not independently re-performed audit procedures. See SCOPE_AND_METHODOLOGY.md.
