# `gcloud source-manager issues`

Manage Secure Source Manager issues. Back to [index](index.md).

### `close`  ⚠️ write

Close a Secure Source Manager issue.

```bash
gcloud source-manager issues close ISSUE
gcloud source-manager issues close 123 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`, `--etag`

### `create`  ⚠️ write

Create a Secure Source Manager issue.

```bash
gcloud source-manager issues create --repository --title
gcloud source-manager issues create --repository=my-repo --region=us-central1 --title='My Issue' --body='Details'
```

- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--title`: The title of the issue.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--body`: The body of the issue.

Flags: `--async`, `--endpoint-mode`

### `delete`  ⚠️ write

Delete a Secure Source Manager issue.

```bash
gcloud source-manager issues delete ISSUE
gcloud source-manager issues delete 123 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `describe`

Describe a Secure Source Manager issue.

```bash
gcloud source-manager issues describe ISSUE
gcloud source-manager issues describe 1 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--endpoint-mode`

### `list`

List Secure Source Manager issues under a repository.

```bash
gcloud source-manager issues list --repository
gcloud source-manager issues list --repository=my-repo --region=us-central1
```

- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `open`  ⚠️ write

Open a Secure Source Manager issue.

```bash
gcloud source-manager issues open ISSUE
gcloud source-manager issues open 123 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`, `--etag`

### `update`  ⚠️ write

Update a Secure Source Manager issue.

```bash
gcloud source-manager issues update ISSUE
gcloud source-manager issues update 123 --repository=my-repo --region=us-central1 --title='Updated Title'
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…
- `--title`: The title of the issue.

Flags: `--async`, `--body`, `--endpoint-mode`
