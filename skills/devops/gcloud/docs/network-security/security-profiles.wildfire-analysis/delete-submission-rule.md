# `gcloud network-security security-profiles wildfire-analysis`

Manage Security Profiles - WildFire Analysis Profile. Back to [security-profiles.wildfire-analysis](../security-profiles.wildfire-analysis.md).

### `delete-submission-rule`  ⚠️ write

Delete a WildFire submission rule from a WildFire Analysis Profile.

```bash
gcloud network-security security-profiles wildfire-analysis delete-submission-rule SECURITY_PROFILE --direction --file-types
gcloud network-security security-profiles wildfire-analysis delete-submission-rule my-wf-profile --organization=1234 --location=global --file-types=ANY_FILE --direction=BOTH
```

- `--file-types`: Types of files that will be submitted to WildFire for analysis. FILE_TYPE must…
- `--direction`: Direction of traffic that will be checked for files to submit to WildFire.…
- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…

Flags: `--async`
