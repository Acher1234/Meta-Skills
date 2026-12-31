# `gcloud network-security security-profiles wildfire-analysis`

Manage Security Profiles - WildFire Analysis Profile. Back to [security-profiles.wildfire-analysis](../security-profiles.wildfire-analysis.md).

### `delete-override`  ⚠️ write

Delete an override from a WildFire Analysis Profile.

```bash
gcloud network-security security-profiles wildfire-analysis delete-override SECURITY_PROFILE (--threat-ids \| --wildfire \| --wildfire-inline-ml)
gcloud network-security security-profiles wildfire-analysis delete-override my-wf-profile --organization=1234 --location=global --threat-ids=12345
gcloud network-security security-profiles wildfire-analysis delete-override my-wf-profile --organization=1234 --location=global --wildfire=HTTP
```

- `--wildfire-inline-ml`: Comma-separated list of protocols to delete the override for WildFire Inline…
- `--threat-ids`: Comma-separated list of WildFire Signature IDs to delete the override for.
- `--wildfire`: Comma-separated list of protocols to delete the override for WildFire threats.…
- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…

Flags: `--async`
