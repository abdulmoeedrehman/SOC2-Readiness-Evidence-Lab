"""Offline SOC 2 readiness exercise. Synthetic inputs; no assurance opinion."""
import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

AS_OF = datetime(2026, 11, 30, 23, 59, tzinfo=timezone.utc)
START = datetime(2026, 9, 1, tzinfo=timezone.utc)
SCHEMAS = {
    "evidence_users.csv": ("user_id", "kind", "employment", "enabled", "mfa", "terminated_at", "disabled_at", "privileged"),
    "evidence_access_reviews.csv": ("user_id", "reviewed_at", "reviewer", "decision"),
    "evidence_changes.csv": ("change_id", "author", "approver", "approved_at", "deployed_at", "tests_passed"),
    "evidence_vulnerabilities.csv": ("vuln_id", "severity", "detected_at", "remediated_at"),
    "evidence_logging.csv": ("system_id", "enabled", "retention_days", "last_alert_test", "alert_received"),
}
CONTROL_IDS = [f"CTL-{i:02}" for i in range(1, 11)]


def timestamp(value):
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("Timestamps require an explicit UTC offset")
    if result > AS_OF:
        raise ValueError("Evidence contains a timestamp after the fixed assessment date")
    return result


def boolean(value):
    if value not in ("true", "false"):
        raise ValueError(f"Expected true or false, received {value!r}")
    return value == "true"


def load_csv(root, filename, fields):
    with (root / filename).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != list(fields):
            raise ValueError(f"{filename}: unexpected headers")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{filename}: empty population cannot support a passing result")
    keys = [r[fields[0]] for r in rows]
    if any(not k for k in keys) or len(keys) != len(set(keys)):
        raise ValueError(f"{filename}: missing or duplicate record ID")
    if any(None in row or any(v is None for v in row.values()) for row in rows):
        raise ValueError(f"{filename}: malformed CSV row")
    return rows


def assess(root):
    root = Path(root)
    data = {name: load_csv(root, name, fields) for name, fields in SCHEMAS.items()}
    results = []

    def record(control, item, ok, detail, file, row):
        results.append(dict(control_id=control, item_id=item, result="PASS" if ok else "FAIL",
                            detail=detail, evidence_file=file, csv_row=row))

    users = data["evidence_users.csv"]
    for row, user in enumerate(users, 2):
        if user["kind"] not in ("human", "service") or user["employment"] not in ("active", "terminated", "not_applicable"):
            raise ValueError("Invalid user classification")
        for field in ("enabled", "mfa", "privileged"):
            boolean(user[field])
        if user["kind"] == "human" and user["employment"] == "not_applicable":
            raise ValueError("Human account missing employment classification")
        if user["kind"] == "service" and user["employment"] != "not_applicable":
            raise ValueError("Service account classification is inconsistent")
        if user["employment"] == "active" and (user["terminated_at"] or user["disabled_at"]):
            raise ValueError("Active human account has inconsistent lifecycle dates")
        if user["kind"] == "human" and user["employment"] == "active" and boolean(user["enabled"]):
            record("CTL-01", user["user_id"], boolean(user["mfa"]), "MFA required for enabled active human accounts", "evidence_users.csv", row)
        if user["kind"] == "human" and user["employment"] == "terminated":
            ended = timestamp(user["terminated_at"])
            disabled = timestamp(user["disabled_at"]) if user["disabled_at"] else None
            if disabled and disabled < ended:
                raise ValueError("Disable date precedes termination; investigate evidence chronology")
            if boolean(user["enabled"]) and disabled:
                raise ValueError("Enabled terminated account also records a disable timestamp")
            if not boolean(user["enabled"]) and not disabled:
                raise ValueError("Disabled account lacks disable timestamp")
            if START <= ended <= AS_OF:
                hours = ((disabled or AS_OF) - ended).total_seconds() / 3600
                ok = not boolean(user["enabled"]) and disabled is not None and hours <= 24
                record("CTL-02", user["user_id"], ok, f"Disable within 24 hours; observed elapsed {hours:.1f}h", "evidence_users.csv", row)

    reviews = {r["user_id"]: (i, r) for i, r in enumerate(data["evidence_access_reviews.csv"], 2)}
    if set(reviews) - {u["user_id"] for u in users}:
        raise ValueError("Access review refers to an unknown account")
    for user in users:
        if user["kind"] == "human" and user["employment"] == "active" and boolean(user["enabled"]) and boolean(user["privileged"]):
            row, review = reviews.get(user["user_id"], (0, None))
            if review:
                if review["decision"] not in ("retain", "revoke"):
                    raise ValueError("Invalid review decision")
                age = (AS_OF - timestamp(review["reviewed_at"])).total_seconds() / 86400
                ok = bool(review["reviewer"].strip()) and review["reviewer"] != user["user_id"] and review["decision"] == "retain" and age <= 90
                detail = f"Independent approval within 90 days; review age {age:.1f} days"
            else:
                ok, detail = False, "No review record found for enabled privileged human account"
            record("CTL-03", user["user_id"], ok, detail, "evidence_access_reviews.csv", row)

    for row, change in enumerate(data["evidence_changes.csv"], 2):
        deployed = timestamp(change["deployed_at"])
        approved = timestamp(change["approved_at"]) if change["approved_at"] else None
        tests = boolean(change["tests_passed"])
        if not change["author"].strip():
            raise ValueError("Change author is missing")
        if START <= deployed <= AS_OF:
            ok = bool(change["approver"].strip()) and change["author"] != change["approver"] and approved is not None and approved <= deployed and tests
            record("CTL-04", change["change_id"], ok, "Independent approval before deployment and passing tests required", "evidence_changes.csv", row)

    for row, vuln in enumerate(data["evidence_vulnerabilities.csv"], 2):
        if vuln["severity"] not in ("critical", "high", "medium", "low"):
            raise ValueError("Invalid vulnerability severity")
        detected = timestamp(vuln["detected_at"])
        fixed = timestamp(vuln["remediated_at"]) if vuln["remediated_at"] else None
        if fixed and fixed < detected:
            raise ValueError("Vulnerability remediation predates detection")
        if vuln["severity"] in ("critical", "high"):
            age = ((fixed or AS_OF) - detected).total_seconds() / 86400
            limit = 7 if vuln["severity"] == "critical" else 14
            record("CTL-05", vuln["vuln_id"], age <= limit, f"{vuln['severity']} remediation deadline {limit} days; elapsed {age:.1f} days", "evidence_vulnerabilities.csv", row)

    for row, log in enumerate(data["evidence_logging.csv"], 2):
        enabled, received = boolean(log["enabled"]), boolean(log["alert_received"])
        days = int(log["retention_days"])
        if days < 0:
            raise ValueError("Negative retention period")
        age = (AS_OF - timestamp(log["last_alert_test"])).total_seconds() / 86400
        ok = enabled and days >= 90 and age <= 30 and received
        record("CTL-06", log["system_id"], ok, f"Logs enabled; retention >=90 days; successful alert test <=30 days old (observed {age:.1f})", "evidence_logging.csv", row)

    for control in CONTROL_IDS[:6]:
        if not any(r["control_id"] == control for r in results):
            raise ValueError(f"{control}: zero eligible records; no passing result can be inferred")
    return results


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def generate(root):
    root = Path(root)
    results = assess(root)  # validate every source before changing generated outputs
    controls = load_csv(root, "CONTROL_MATRIX.csv", ("control_id", "criterion", "control", "owner", "frequency", "method", "evidence", "test_procedure", "manual_result"))
    if [c["control_id"] for c in controls] != CONTROL_IDS:
        raise ValueError("Control matrix must contain CTL-01 through CTL-10 in order")
    summaries, findings = [], []
    for control in controls:
        observations = [r for r in results if r["control_id"] == control["control_id"]]
        failed = [r for r in observations if r["result"] == "FAIL"]
        state = ("FAIL" if failed else "PASS") if observations else control["manual_result"]
        if not observations and state not in ("INSUFFICIENT", "LIMITED_SUPPORT"):
            raise ValueError("Manual outcomes require an explicitly documented workpaper conclusion")
        summaries.append((control, state, len(observations), len(failed)))
        if state in ("FAIL", "INSUFFICIENT"):
            findings.append(dict(finding_id=f"F-{len(findings)+1:02}", control_id=control["control_id"], criterion=control["criterion"],
                                 classification="Observed exception" if failed else "Evidence gap",
                                 affected_items=";".join(r["item_id"] for r in failed) if failed else "See MANUAL_WORKPAPERS.md",
                                 owner=control["owner"], status="OPEN", closure_requirement=control["test_procedure"]))
    counts = Counter(state for _, state, _, _ in summaries)
    text = ["# SOC 2 Readiness Exercise — Results", "", "**SYNTHETIC CASE STUDY. No client work, audit opinion, certification, or assurance.**", "",
            "Assessment date: 2026-11-30 23:59 UTC. Historical event window: 2026-09-01 through assessment date.", "",
            f"10 selected controls; {len(results)} automated resource observations; {sum(r['result']=='FAIL' for r in results)} failed observations; {len(findings)} open findings.", "",
            "| Local test outcome | Controls |", "| --- | ---: |"]
    text += [f"| {state} | {counts[state]} |" for state in ("PASS", "FAIL", "LIMITED_SUPPORT", "INSUFFICIENT")]
    text += ["", "A PASS means only that the stated local rule matched the supplied fixtures. It does not establish SOC 2 compliance, evidence authenticity, population completeness, or sustained operating effectiveness.", "",
             "| Control | Mapping | Outcome | Observations | Failures |", "| --- | --- | --- | ---: | ---: |"]
    text += [f"| {c['control_id']} {c['control']} | {c['criterion']} | {s} | {n} | {f} |" for c, s, n, f in summaries]
    text += ["", "## Remediation decisions", "", "1. Prioritize F-02: disable the terminated account and investigate activity after departure.",
             "2. Address MFA, stale privileged approval, deployment approval, and overdue vulnerability exceptions. Preserve original evidence and record new corrective evidence separately.",
             "3. Obtain the missing risk approval, incident exercise records, and vendor review analysis. Evidence gaps are not proof that the underlying activity never occurred.",
             "4. Retest after corrective evidence is available. Historical exceptions remain in the original assessment period; a later fix cannot retroactively make that period clean.", "",
             "Target dates and severity should be assigned with control owners after impact assessment; this lab does not invent approved commitments.", "",
             "## Limitations", "", "Only ten selected controls were assessed. Multiple Common Criteria areas are untested. Five CSV sources are synthetic exports; there are no live integrations. Manual workpapers describe limited design support or missing evidence. They are not independently re-performed audit procedures. See SCOPE_AND_METHODOLOGY.md.", ""]
    write_csv(root / "TEST_RESULTS.csv", results)
    write_csv(root / "FINDINGS.csv", findings)
    (root / "ASSESSMENT_REPORT.md").write_text("\n".join(text), encoding="utf-8")
    return dict(controls=len(controls), observations=len(results), failed_observations=sum(r["result"] == "FAIL" for r in results), findings=len(findings), outcomes=dict(counts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    try:
        print(json.dumps(generate(args.root), indent=2))
    except (ValueError, OSError, KeyError) as error:
        parser.exit(2, f"Evidence validation failed; reports were not refreshed: {error}\n")
