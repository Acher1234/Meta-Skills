# `gcloud iam simulator`

Understand how an IAM policy change could impact access before deploying the change. Back to [index](index.md).

### `replay-recent-access`  ⚠️ write

Determine affected recent access attempts before IAM policy change deployment.

```bash
gcloud iam simulator replay-recent-access RESOURCE POLICY_FILE
gcloud iam simulator replay-recent-access projects/project-id path/to/policy_file.json
```
