# `gcloud logging saved-queries`

Manage Cloud Logging saved queries. Back to [index](index.md).

### `create`  ⚠️ write

Create a Logging saved query.

```bash
gcloud logging saved-queries create --display-name --location (--sql-query-text) --visibility
gcloud logging saved-queries create --id=my-saved-query --location=global --display-name="My saved query" --visibility=private --sql-query-text="SELECT * FROM my_table"
```

- `--location`: Location to create the saved query in.
- `--display-name`: Display name for the saved query.
- `--visibility`: Visibility of the saved query. _VISIBILITY_ must be one of: *private*, *shared*.
- `--sql-query-text`: SQL query text.
- `--id`: ID of the saved query to create.

Flags: `--billing-account`, `--description`, `--folder`, `--log-filter`, `--organization`, `--project`, `--summary-field-end`, `--summary-field-start`, `--summary-fields`

### `delete`  ⚠️ write

Delete a Logging saved query.

```bash
gcloud logging saved-queries delete ID --location
gcloud logging saved-queries delete MY_QUERY_ID --project=MY_PROJECT_ID --location=global
```

- `--location`: Location of the saved query to delete.
- `--project`: Project of the saved query to delete. The Google Cloud project ID to use for…

Flags: `--billing-account`, `--folder`, `--organization`

### `describe`

A command that describes a Logging saved query.

```bash
gcloud logging saved-queries describe ID --location
gcloud logging saved-queries describe ID --project=PROJECT_ID --location=LOCATION
```

- `--location`: Location of the saved query to describe.
- `--project`: Project of the saved query to describe. The Google Cloud project ID to use for…

Flags: `--billing-account`, `--folder`, `--organization`

### `list`

List Logging saved queries.

```bash
gcloud logging saved-queries list --location
gcloud logging saved-queries list --location=LOCATION --project=PROJECT_ID
```

- `--location`: Location of the saved queries to list.
- `--project`: Project of the parent resource for saved queries to list. The Google Cloud…

Flags: `--billing-account`, `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update Logging saved queries.

```bash
gcloud logging saved-queries update SAVED_QUERY_ID
gcloud logging saved-queries update my-saved-query --display-name="New Name" --description="New Description"
```

- `--location`: Location of the saved query.
- `--display-name`: The display name of the saved query.
- `--description`: The description of the saved query.

Flags: `--billing-account`, `--folder`, `--log-filter`, `--name`, `--organization`, `--project`, `--sql-query-text`, `--summary-field-end`, `--summary-field-start`, `--visibility` (+3 more: `--help`)
