# `gcloud source-manager issues comments`

Manage Secure Source Manager issue comments. Back to [index](index.md).

### `create`  ⚠️ write

Create a Secure Source Manager issue comment.

```bash
gcloud source-manager issues comments create --body --issue
gcloud source-manager issues comments create --issue=123 --repository=my-repo --region=us-central1 --body='My comment'
```

- `--issue`: ID of the issue or fully qualified identifier for the issue. To set the…
- `--body`: The body of the issue comment.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `delete`  ⚠️ write

Delete a Secure Source Manager issue comment.

```bash
gcloud source-manager issues comments delete ISSUE_COMMENT
gcloud source-manager issues comments delete 456 --issue=123 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--issue`: Secure Source Manager issue. To set the `issue` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `describe`

Describe a Secure Source Manager issue comment.

```bash
gcloud source-manager issues comments describe ISSUE_COMMENT
gcloud source-manager issues comments describe 456 --issue=123 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--issue`: Secure Source Manager issue. To set the `issue` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--endpoint-mode`

### `list`

List Secure Source Manager comments under an issue.

```bash
gcloud source-manager issues comments list --issue
gcloud source-manager issues comments list --issue=123 --repository=my-repo --region=us-central1
```

- `--issue`: ID of the issue or fully qualified identifier for the issue. To set the…
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Secure Source Manager issue comment.

```bash
gcloud source-manager issues comments update ISSUE_COMMENT --body
gcloud source-manager issues comments update 456 --issue=123 --repository=my-repo --region=us-central1 --body='New message'
```

- `--body`: The new body of the issue comment.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--issue`: Secure Source Manager issue. To set the `issue` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`
