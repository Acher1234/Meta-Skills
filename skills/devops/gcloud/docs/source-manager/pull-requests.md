# `gcloud source-manager pull-requests`

Manage Secure Source Manager pull requests. Back to [index](index.md).

### `close`  ⚠️ write

Close a Secure Source Manager pull request.

```bash
gcloud source-manager pull-requests close PULL_REQUEST
gcloud source-manager pull-requests close 1 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `create`  ⚠️ write

Create a Secure Source Manager pull request.

```bash
gcloud source-manager pull-requests create --base-branch --head-branch --repository --title
gcloud source-manager pull-requests create --repository=my-repo --region=us-central1 --title="My pull request" --body="My pull request description" --base-branch="main" --head-branch="new-branch"
```

- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--title`: The title of the pull request.
- `--base-branch`: The branch to merge changes in.
- `--head-branch`: The branch containing the changes to be merged.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--async`, `--body`, `--endpoint-mode`

### `describe`

Describe a Secure Source Manager pull request.

```bash
gcloud source-manager pull-requests describe PULL_REQUEST
gcloud source-manager pull-requests describe 1 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--endpoint-mode`

### `list`

List Secure Source Manager pull requests under a repository.

```bash
gcloud source-manager pull-requests list --repository
gcloud source-manager pull-requests list --repository=my-repo --region=us-central1
```

- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-file-diffs`

List Secure Source Manager pull request file diffs.

```bash
gcloud source-manager pull-requests list-file-diffs PULL_REQUEST
gcloud source-manager pull-requests list-file-diffs 1 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `merge`  ⚠️ write

Merge a Secure Source Manager pull request.

```bash
gcloud source-manager pull-requests merge PULL_REQUEST
gcloud source-manager pull-requests merge 1 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `open`  ⚠️ write

Open a Secure Source Manager pull request.

```bash
gcloud source-manager pull-requests open PULL_REQUEST
gcloud source-manager pull-requests open 1 --repository=my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `update`  ⚠️ write

Update a Secure Source Manager pull request.

```bash
gcloud source-manager pull-requests update PULL_REQUEST
gcloud source-manager pull-requests update 1 --repository=my-repo --region=us-central1 --title='Updated Title'
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--repository`: Secure Source Manager repository. To set the `repository` attribute: * provide…
- `--title`: The title of the pull request.

Flags: `--async`, `--body`, `--endpoint-mode`
