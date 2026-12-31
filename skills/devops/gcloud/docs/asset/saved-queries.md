# `gcloud asset saved-queries`

Manage Cloud Asset Inventory saved queries. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud Asset Inventory saved query.

```bash
gcloud asset saved-queries create QUERY_ID (--folder \| --organization \| --project) --query-file-path
gcloud asset saved-queries create query-id-1 --project=p1
```

- `--folder`: Folder of the saved query.
- `--organization`: Organization of the saved query.
- `--query-file-path`: Path to JSON or YAML file that contains the query.
- `--project`: Project of the saved query. The Google Cloud project ID to use for this…

Flags: `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Cloud Asset Inventory saved query.

```bash
gcloud asset saved-queries delete QUERY_ID (--folder \| --organization \| --project)
gcloud asset saved-queries delete query1 --project=p1
```

- `--folder`: Folder of the saved query.
- `--organization`: Organization of the saved query.
- `--project`: Project of the saved query. The Google Cloud project ID to use for this…

### `describe`

Describe a Cloud Asset Inventory saved query.

```bash
gcloud asset saved-queries describe QUERY_ID (--folder \| --organization \| --project)
gcloud asset saved-queries describe query1 --project=p1
```

- `--folder`: Folder of the saved query.
- `--organization`: Organization of the saved query.
- `--project`: Project of the saved query. The Google Cloud project ID to use for this…

### `list`

List Cloud Asset Inventory saved query.

```bash
gcloud asset saved-queries list (--folder \| --organization \| --project)
gcloud asset saved-queries list --organization=org1
```

- `--folder`: Folder of the saved query.
- `--project`: Project of the saved query. The Google Cloud project ID to use for this…
- `--organization`: Organization of the saved query.

### `update`  ⚠️ write

Update an existing Cloud Asset Inventory saved query.

```bash
gcloud asset saved-queries update QUERY_ID (--folder \| --organization \| --project)
gcloud asset saved-queries update query-id-1 --project=p1
```

- `--folder`: Folder of the saved query.
- `--organization`: Organization of the saved query.
- `--project`: Project of the saved query. The Google Cloud project ID to use for this…

Flags: `--description`, `--query-file-path` (+3 more: `--help`)
