# `gcloud access-approval requests`

Manage Access Approval requests. Back to [index](index.md).

### `approve`  ⚠️ write

Approve an Access Approval request.

```bash
gcloud access-approval requests approve NAME
gcloud access-approval requests approve projects/12345/approvalRequests/abc123
```

### `dismiss`  ⚠️ write

Dismiss an Access Approval request.

```bash
gcloud access-approval requests dismiss NAME
gcloud access-approval requests dismiss projects/12345/approvalRequests/abc123
```

### `get`

Get an Access Approval request.

```bash
gcloud access-approval requests get NAME
gcloud access-approval requests get projects/my-project-123/approvalRequests/abc123
```

### `invalidate`  ⚠️ write

Invalidate an Access Approval request.

```bash
gcloud access-approval requests invalidate NAME
gcloud access-approval requests invalidate projects/12345/approvalRequests/abc123
```

### `list`

List Access Approval requests.

```bash
gcloud access-approval requests list
gcloud access-approval requests list --project=my-project-123 --state=all
gcloud access-approval requests list --organization=999
```

- `--project`: Project number or id. Only one of --project, --folder, or --organization can…
- `--state`: filter for request state
- `--organization`: Organization number. Either --project, --folder, or --organization must be…

Flags: `--filter`, `--folder`, `--limit`, `--page-size`, `--sort-by`
