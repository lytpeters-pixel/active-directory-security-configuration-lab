# Active Directory Security Configuration Lab

An offline comparison of four declared directory and member-policy observations against an isolated-lab baseline. It provides a starting point for discussing evidence quality, policy scope, compatibility and retesting.

## Reproduce the synthetic comparison

Use Python 3.9 or newer. No additional packages, Windows installation or network connection is required for these fixture checks.

```sh
python3 -m ad_review lab/baseline.json
python3 -m ad_review lab/hardened.json
python3 -m unittest discover -s tests -v
```

```mermaid
flowchart LR
    A[Sanitized policy observations] --> B[Type and scope checks]
    B --> C[Baseline comparison]
    C --> D[Evidence gaps and follow-ups]
```

`ad_review/` contains the offline rules, `lab/` contains declared synthetic values and `tests/` asserts both weak and hardened scenarios. Review the [baseline](evidence/baseline.json) and [hardened](evidence/hardened.json) CLI outputs.

## Personal Windows lab validation

In a disposable isolated domain you control, use a domain controller and a separate supported member client. Record OS versions, policy scope and effective settings. Compare controller LDAP signing and channel binding with the intended baseline; independently check a supported member's Windows LAPS policy and the controller's security group audit policy. Verify that expected audit records reach the authorized collection point. Fill in the exact effective setting, source, date and result for each control in a private copy of the [evidence template](lab/observation-template.md). Remove domain names, account names, SIDs and machine details before sharing. [Microsoft LDAP signing](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-signing) · [Microsoft LDAP channel binding](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/ldap-channel-binding)

The inputs are normalized declarations. They do not establish effective GPO precedence, client compatibility, event ingestion, or deployment compliance. Windows lab validation and Peter Olaitan's independent reproduction are pending. Implementation and synthetic test execution were AI-assisted.
