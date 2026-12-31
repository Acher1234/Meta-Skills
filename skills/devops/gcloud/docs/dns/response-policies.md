# `gcloud dns response-policies`

Manage your Cloud DNS response policy. Back to [index](index.md).

### `create`  ⚠️ write

Creates a new Cloud DNS response policy.

```bash
gcloud dns response-policies create RESPONSE_POLICIES --description
```

- `--description`: A description of the response policy.
- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--gkeclusters`, `--networks`

### `delete`  ⚠️ write

Deletes a Cloud DNS response policy.

```bash
gcloud dns response-policies delete RESPONSE_POLICIES
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

### `describe`

Describes a Cloud DNS response policy.

```bash
gcloud dns response-policies describe RESPONSE_POLICIES
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

### `list`

Displays the list of all Cloud DNS response policies in a given project.

```bash
gcloud dns response-policies list
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a Cloud DNS response policy.

```bash
gcloud dns response-policies update RESPONSE_POLICIES
```

- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--description`, `--gkeclusters`, `--networks`
