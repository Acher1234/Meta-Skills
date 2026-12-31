# `gcloud network-security security-profiles wildfire-analysis`

Manage Security Profiles - WildFire Analysis Profile. Back to [security-profiles.wildfire-analysis](../security-profiles.wildfire-analysis.md).

### `update-override`  ⚠️ write

Update an override in a WildFire Analysis Profile.

```bash
gcloud network-security security-profiles wildfire-analysis update-override SECURITY_PROFILE --action (--threat-ids \| --wildfire \| --wildfire-inline-ml)
gcloud network-security security-profiles wildfire-analysis update-override my-wf-profile --organization=1234 --location=global --threat-ids=12345 --action=ALLOW
gcloud network-security security-profiles wildfire-analysis update-override my-wf-profile --organization=1234 --location=global --wildfire=HTTP --action=DENY
```

- `--wildfire-inline-ml`: Comma-separated list of protocols to override the action for WildFire Inline…
- `--threat-ids`: Comma-separated list of WildFire Signature IDs to override the action for. If…
- `--action`: The action to take for this override. _ACTION_ must be one of: *DEFAULT*,…
- `--wildfire`: Comma-separated list of protocols to override the action for WildFire threats.…
- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--async`, `--organization`
