"""Evaluate normalized, synthetic directory policy observations offline."""

import argparse
import json
from pathlib import Path

RULES = {
    "ldap_signing": ("required", {"required", "optional", "unknown"},
                     "Review legacy client compatibility and validate signing at the domain controller."),
    "ldap_channel_binding": ("always", {"always", "when_supported", "never", "unknown"},
                             "Verify TLS client compatibility and review channel binding audit events before enforcing."),
    "laps_managed": ("enabled", {"enabled", "disabled", "unknown"},
                     "Deploy Windows LAPS for supported members and review password read permissions."),
    "privileged_group_audit": ("enabled", {"enabled", "disabled", "unknown"},
                               "Enable auditing for security group changes and verify event collection."),
}


def assess(document):
    if (not isinstance(document, dict) or set(document) != {"environment", "policies"}
            or document["environment"] != "isolated-lab" or not isinstance(document["policies"], dict)):
        raise ValueError("expected isolated-lab evidence")
    policy = document["policies"]
    if policy.keys() - RULES.keys():
        raise ValueError("unknown policy key")
    rows = []
    for control, (expected, allowed, guidance) in RULES.items():
        value = policy.get(control, "unknown")
        if not isinstance(value, str) or value not in allowed:
            raise ValueError(f"invalid declared value for {control}")
        if value == "unknown":
            status = "insufficient_evidence"
        elif value == expected:
            status = "meets_lab_baseline"
        else:
            status = "review"
        rows.append({"control": control, "declared": value, "expected": expected, "status": status,
                     "follow_up": guidance})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    try:
        with args.snapshot.open("rb") as source:
            raw = source.read(65537)
        if len(raw) > 65536:
            raise ValueError("snapshot exceeds 64 KiB")
        result = assess(json.loads(raw))
    except (OSError, ValueError, RecursionError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
