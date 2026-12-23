# Manual workpapers — synthetic exercise

All people, approvals, records, and conclusions below are invented learning fixtures. No real interview, walkthrough, or audit occurred. Reviewer role: portfolio analyst. Assessment date: November 30, 2026. Mapping supports selected criteria; it does not satisfy an entire criterion by itself.

## WP-07 — Policy ownership and approval (CTL-07 / CC5.3)

**Objective:** Determine whether security expectations have documented ownership and approval.

**Provided fixture:** `POL-001`, Security Operations Standard v1.0. Owner: GRC Lead. Fictional approver role: CTO. Approval date: August 20, 2026. Next review: August 20, 2027. The fixture's rules are: human MFA; disable departed users within 24 hours; independent privileged access approval every 90 days; independent approval and successful tests before standard deployment; critical/high vulnerability remediation within 7/14 days; enabled logs with 90-day retention and a successful alert test every 30 days. Risk assessments and critical vendor reviews occur annually and on relevant changes; incident exercises occur annually.

**Procedure performed in this exercise:** Read the supplied policy fixture and compare its rules with CTL-01 through CTL-06. Check presence of an owner, approver role, approval date, and review date. All are present in the fixture.

**Conclusion: LIMITED_SUPPORT.** The fixture supports a narrowly defined policy-design example. It cannot prove approval authenticity, policy communication, employee acknowledgment, or implementation. Automated exceptions in other controls also demonstrate why a policy document is insufficient evidence of operation.

**Evidence request:** In a real assessment obtain the controlled policy repository record, approval history, communication records, and implementation walkthroughs. Do not mark the broader criterion effective based on this paragraph.

## WP-08 — Risk assessment approval (CTL-08 / CC3.2)

**Objective:** Determine whether a current assessment identifies relevant risks and documents accountable treatment decisions.

**Provided fixture:** `RA-DRAFT-01`, draft dated November 1, 2026, listing unauthorized access, unapproved changes, delayed vulnerability fixes, and supplier disruption. The draft includes impact narratives but omits management approval, named treatment owners, treatment dates, and acceptance rationale. No signed or workflow-approved final assessment is supplied.

**Procedure:** Inspect the four draft entries and required decision fields. Identify the omissions. Do not infer that the organization's full risk population consists of these four items.

**Conclusion: INSUFFICIENT.** The draft does not support a conclusion about approved risk assessment and treatment decisions. This is an evidence gap, not proof that management never performed a risk assessment.

**Finding link:** CTL-08 in FINDINGS.csv. Owner: GRC. Closure requires an approved final assessment, justified treatment decisions, and owners; verify consistency with scoped systems and commitments. Merely uploading another draft does not close the gap.

## WP-09 — Incident response exercise (CTL-09 / CC7.4)

**Objective:** Assess support for execution and evaluation of the incident response program.

**Provided fixture:** `IR-PLAN-01`, outline with triage, containment, recovery, communication, and escalation roles. A calendar note proposes a tabletop on October 15, 2026. No completed exercise record, participant attendance, decision log, incident tickets, or follow-up evidence is supplied.

**Procedure:** Compare the plan outline and invitation with evidence required to substantiate an exercise. An invitation establishes intent, not completion. The outline alone cannot establish response quality.

**Conclusion: INSUFFICIENT.** No conclusion about operational effectiveness or exercise completion is possible. The annual exercise frequency is a fictional company policy choice, not a universal SOC 2 deadline.

**Finding link:** CTL-09. Owner: Security Operations. Request original exercise or actual incident records, assess decisions and communications, and track improvements to closure. If no exercise occurred, schedule one and retain new evidence without backdating the original assessment.

## WP-10 — Critical vendor review (CTL-10 / CC9.2)

**Objective:** Determine whether reliance on the hosting provider is evaluated and residual risk accepted by an accountable owner.

**Provided fixture:** `VEN-001`, hosting provider inventory entry, classified critical. The only supplied assurance artifact is a fictional marketing statement saying a SOC 2 report is available. The actual report, period, system boundaries, opinion, exceptions, subservice organization treatment, and complementary user entity controls (CUECs) are unavailable.

**Procedure:** Inspect supplied evidence against the review request. A marketing statement does not support review of report scope or control responsibilities.

**Conclusion: INSUFFICIENT.** Do not invent a clean opinion or claim the vendor passed. A vendor's SOC 2 report would not automatically satisfy the customer's controls.

**Finding link:** CTL-10. Owner: Vendor Owner. Obtain authorized report access, verify relevant services and coverage period, assess exceptions and subservice dependencies, map relevant CUECs to internal owners, resolve any coverage gap, and document residual risk. Avoid uploading a real restricted-use report to this public repository.

## Review boundary

These four workpapers are deliberately limited. Their conclusions are entered manually in CONTROL_MATRIX.csv and summarized by the script; the script does not read documents or perform professional judgment. An independent qualified practitioner would determine appropriate procedures and evidence for an actual engagement.
