# `gcloud access-context-manager authorized-orgs`

Manage Access Context Manager authorized organizations descriptions. Back to [index](index.md).

### `create`  ⚠️ write

Create a new authorized organizations description.

```bash
gcloud access-context-manager authorized-orgs create AUTHORIZED_ORGS_DESC --asset-type --authorization-direction --authorization-type
gcloud access-context-manager authorized-orgs create --orgs=organizations/ORGANIZATION_ID \
```

- `--asset-type`: The asset type of this authorized organizations description. For example,…
- `--authorization-direction`: Authorization direction of this authorization relationship. Specifies whether…
- `--authorization-type`: The authorization type of the authorized organizations description. For…
- `--orgs`: Comma-separated list of organizations (in the following format:…

Flags: `--async`, `--policy`

### `delete`  ⚠️ write

Delete an authorized organizations description.

```bash
gcloud access-context-manager authorized-orgs delete AUTHORIZED_ORGS_DESC
gcloud access-context-manager authorized-orgs delete my_authorized_orgs_desc_id
```

Flags: `--async`, `--policy`

### `describe`

Show details about an authorized organizations description.

```bash
gcloud access-context-manager authorized-orgs describe AUTHORIZED_ORGS_DESC
gcloud access-context-manager authorized-orgs describe my_authorized_orgs_desc_id
```

Flags: `--policy`

### `list`

List authorized organizations descriptions.

```bash
gcloud access-context-manager authorized-orgs list
gcloud access-context-manager authorized-orgs list
```

Flags: `--filter`, `--limit`, `--page-size`, `--policy`, `--sort-by`

### `update`  ⚠️ write

Update the organizations for an existing authorized organizations description.

```bash
gcloud access-context-manager authorized-orgs update AUTHORIZED_ORGS_DESC
gcloud access-context-manager authorized-orgs update my-authorized-orgs --add-orgs="organizations/ORGANIZATION_ID,organizations/ORGANIZATION_ID"
```

- `--add-orgs`: Append the given values to the current orgs.

Flags: `--policy`, `--set-orgs` (+2 more: `--help`)
