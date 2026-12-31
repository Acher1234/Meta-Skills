# `gcloud source-manager branch-rules`

Manage Secure Source Manager branch rules. Back to [index](index.md).

### `create`  ⚠️ write

Create a Secure Source Manager branch rule.

```bash
gcloud source-manager branch-rules create BRANCH_RULE --include-pattern
gcloud source-manager branch-rules create my-rule --repository=my-repo --region=us-central1 --include-pattern=main --require-pull-request
```

- `--include-pattern`: The pattern of the branch that can match to this branch rule.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…
- `--require-pull-request`: Determines if a pull request is required.

Flags: `--allow-stale-reviews`, `--async`, `--disabled`, `--endpoint-mode`, `--minimum-approvals-count`, `--minimum-reviews-count`, `--require-code-owner-approval`, `--require-comments-resolved`, `--require-linear-history`

### `delete`  ⚠️ write

Delete a Secure Source Manager branch rule.

```bash
gcloud source-manager branch-rules delete BRANCH_RULE
gcloud source-manager branch-rules delete my-rule --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `describe`

Describe a Secure Source Manager branch rule.

```bash
gcloud source-manager branch-rules describe BRANCH_RULE
gcloud source-manager branch-rules describe my-rule --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--endpoint-mode`

### `list`

List Secure Source Manager branch rules.

```bash
gcloud source-manager branch-rules list --repository
gcloud source-manager branch-rules list --repository=my-repo --region=us-central1
```

- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Secure Source Manager branch rule.

```bash
gcloud source-manager branch-rules update BRANCH_RULE
gcloud source-manager branch-rules update my-rule --repository=my-repo --region=us-central1 --disabled
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…
- `--disabled`: Determines if the branch rule is disabled. Use `--disabled` to enable and…

Flags: `--allow-stale-reviews`, `--async`, `--endpoint-mode`, `--include-pattern`, `--minimum-approvals-count`, `--minimum-reviews-count`, `--require-code-owner-approval`, `--require-comments-resolved`, `--require-linear-history`, `--require-pull-request`
