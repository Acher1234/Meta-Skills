# `gcloud network-security security-profiles wildfire-analysis`

Manage Security Profiles - WildFire Analysis Profile. Back to [security-profiles.wildfire-analysis](../security-profiles.wildfire-analysis.md).

### `delete-inline-cloud-analysis-rule`  ⚠️ write

Delete a WildFire inline cloud analysis rule from a WildFire Analysis Profile.

```bash
gcloud network-security security-profiles wildfire-analysis delete-inline-cloud-analysis-rule SECURITY_PROFILE --action --direction --file-types
gcloud network-security security-profiles wildfire-analysis delete-inline-cloud-analysis-rule my-wf-profile --organization=1234 --location=global --file-types=ANY_FILE --direction=BOTH --action=ALLOW
```

- `--file-types`: Types of files that will be submitted to WildFire for analysis. FILE_TYPE must…
- `--direction`: Direction of traffic that will be checked for files to submit to WildFire.…
- `--action`: Action to take when Inline Cloud Analysis detects a threat. _ACTION_ must be…
- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…

Flags: `--async`
