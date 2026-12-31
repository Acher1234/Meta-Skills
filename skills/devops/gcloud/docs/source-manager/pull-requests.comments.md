# `gcloud source-manager pull-requests comments`

Manage Secure Source Manager pull request comments. Back to [index](index.md).

### `batch-create`  ⚠️ write

Batch create Secure Source Manager pull request comments.

```bash
gcloud source-manager pull-requests comments batch-create --comments-file --pull-request
gcloud source-manager pull-requests comments batch-create --pull-request=1 --repository=my-repo --region=us-central1 --comments-file=comments.yaml
```

- `--pull-request`: ID of the pull_request or fully qualified identifier for the pull_request. To…
- `--comments-file`: Path to a YAML or JSON file containing a list of pull request comments to…
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `create`  ⚠️ write

Create a Secure Source Manager pull request comment.

```bash
gcloud source-manager pull-requests comments create --body --pull-request
gcloud source-manager pull-requests comments create --pull-request=1 --repository=my-repo --region=us-central1 --body='My comment'
```

- `--pull-request`: ID of the pull_request or fully qualified identifier for the pull_request. To…
- `--body`: The body of the pull request comment.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `delete`  ⚠️ write

Delete a Secure Source Manager pull request comment.

```bash
gcloud source-manager pull-requests comments delete PULL_REQUEST_COMMENT
gcloud source-manager pull-requests comments delete 123 --pull-request=1 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--pull-request`: Secure Source Manager pull request. To set the `pull-request` attribute: *…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `describe`

Describe a Secure Source Manager pull request comment.

```bash
gcloud source-manager pull-requests comments describe PULL_REQUEST_COMMENT
gcloud source-manager pull-requests comments describe 123 --pull-request=1 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--pull-request`: Secure Source Manager pull request. To set the `pull-request` attribute: *…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--endpoint-mode`

### `list`

List Secure Source Manager comments under a pull request.

```bash
gcloud source-manager pull-requests comments list --pull-request
gcloud source-manager pull-requests comments list --pull-request=1 --repository=my-repo --region=us-central1
```

- `--pull-request`: ID of the pull_request or fully qualified identifier for the pull_request. To…
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `resolve`  ⚠️ write

Resolve Secure Source Manager pull request comments.

```bash
gcloud source-manager pull-requests comments resolve --comments --pull-request
gcloud source-manager pull-requests comments resolve --pull-request=1 --repository=my-repo --region=us-central1 --comments=comment-1,comment-2
```

- `--pull-request`: ID of the pull_request or fully qualified identifier for the pull_request. To…
- `--comments`: The list of pull request comment IDs to resolve.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--auto-fill`, `--endpoint-mode`

### `unresolve`  ⚠️ write

Unresolve Secure Source Manager pull request comments.

```bash
gcloud source-manager pull-requests comments unresolve --comments --pull-request
gcloud source-manager pull-requests comments unresolve --pull-request=1 --repository=my-repo --region=us-central1 --comments=comment-1,comment-2
```

- `--pull-request`: ID of the pull_request or fully qualified identifier for the pull_request. To…
- `--comments`: The list of pull request comment IDs to unresolve.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--auto-fill`, `--endpoint-mode`

### `update`  ⚠️ write

Update a Secure Source Manager pull request comment.

```bash
gcloud source-manager pull-requests comments update PULL_REQUEST_COMMENT --body
gcloud source-manager pull-requests comments update 123 --pull-request=1 --repository=my-repo --region=us-central1 --body='New message'
```

- `--body`: The new body of the pull request comment.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--pull-request`: Secure Source Manager pull request. To set the `pull-request` attribute: *…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`
