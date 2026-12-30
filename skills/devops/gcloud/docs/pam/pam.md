# `gcloud pam`

Manage Privileged Access Manager (PAM) entitlements and grants. Back to [index](index.md).

### `check-onboarding-status`  ⚠️ write

Check Privileged Access Manager (PAM) onboarding status for a resource.

```bash
gcloud pam check-onboarding-status --location
gcloud pam check-onboarding-status --project=sample-project --location=global
gcloud pam check-onboarding-status --folder=FOLDER_ID --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--folder`: The name of the folder To set the `folder` attribute: * provide the argument…

Flags: `--organization`
