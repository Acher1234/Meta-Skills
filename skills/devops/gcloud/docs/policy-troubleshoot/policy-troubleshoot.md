# `gcloud policy-troubleshoot`

Troubleshoot Google Cloud Platform policies. Back to [index](index.md).

### `iam`  ⚠️ write

Troubleshoot the IAM Policy.

```bash
gcloud policy-troubleshoot iam RESOURCE --permission --principal-email
gcloud policy-troubleshoot iam //cloudresourcemanager.googleapis.com/projects/project-id \
```

- `--permission`: Cloud IAM permission to check, e.g. "resourcemanager.projects.get".
- `--principal-email`: Email address that identifies the principal to check. Only Google Accounts and…

Flags: `--destination-ip`, `--destination-port`, `--request-time`, `--resource-name`, `--resource-service`, `--resource-type`
