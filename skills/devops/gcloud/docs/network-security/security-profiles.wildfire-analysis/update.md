# `gcloud network-security security-profiles wildfire-analysis`

Manage Security Profiles - WildFire Analysis Profile. Back to [security-profiles.wildfire-analysis](../security-profiles.wildfire-analysis.md).

### `update`  ⚠️ write

Update a WildFire Analysis Security Profile.

```bash
gcloud network-security security-profiles wildfire-analysis update SECURITY_PROFILE
gcloud network-security security-profiles wildfire-analysis update my-wildfire-security-profile --organization=1234 --location=global --no-wildfire-realtime-lookup --analyze-windows-executables --no-analyze-shell
gcloud network-security security-profiles wildfire-analysis update my-wildfire-security-profile --organization=1234 --location=global --update-labels=key1=value1,key2=value2
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…
- `--analyze-windows-executables`: Enable machine learning engine to dynamically detect malicious PE files. Use…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--analyze-elf`, `--analyze-macho`, `--analyze-ms-office`, `--analyze-ooxml`, `--analyze-powershell-script-1`, `--analyze-powershell-script-2`, `--analyze-shell`, `--async`, `--description`, `--wildfire-realtime-lookup` (+2 more: `--help`)
