# `gcloud network-security security-profiles wildfire-analysis`

Manage Security Profiles - WildFire Analysis Profile. Back to [security-profiles.wildfire-analysis](../security-profiles.wildfire-analysis.md).

### `delete-inline-ml-exception`  ⚠️ write

Delete a WildFire inline machine learning exception from a WildFire Analysis Profile.

```bash
gcloud network-security security-profiles wildfire-analysis delete-inline-ml-exception SECURITY_PROFILE --partial-hash
gcloud network-security security-profiles wildfire-analysis delete-inline-ml-exception my-wf-profile --organization=1234 --location=global --partial-hash=12345abcdef
gcloud network-security security-profiles wildfire-analysis delete-inline-ml-exception my-wf-profile --organization=1234 --location=global --partial-hash=12345abcdef --filename=virus.exe
```

- `--partial-hash`: Machine learning partial hash of the file.
- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…
- `--filename`: Name of the file.

Flags: `--async`
