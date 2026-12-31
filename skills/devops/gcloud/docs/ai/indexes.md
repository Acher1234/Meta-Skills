# `gcloud ai indexes`

Manage Vertex AI indexes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Vertex AI index.

```bash
gcloud ai indexes create --display-name --metadata-file
```

- `--display-name`: Display name of the index.
- `--metadata-file`: Path to a local JSON file that contains the additional metadata information…
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--description`, `--encryption-kms-key-name`, `--index-update-method`, `--labels`, `--metadata-schema-uri`

### `delete`  ⚠️ write

Delete an existing Vertex AI index.

```bash
gcloud ai indexes delete INDEX
```

- `--region`: Cloud region for the index. To set the `region` attribute: * provide the…

### `describe`

Gets detailed index information about the given index id.

```bash
gcloud ai indexes describe INDEX
```

- `--region`: Cloud region for the index. To set the `region` attribute: * provide the…

### `list`

Lists the indexes of the given project and region.

```bash
gcloud ai indexes list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-datapoints`  ⚠️ write

Remove data points from the specified index.

```bash
gcloud ai indexes remove-datapoints INDEX (--datapoint-ids \| --datapoints-from-file)
```

- `--datapoint-ids`: List of index datapoint ids to be removed from the index.
- `--datapoints-from-file`: Path to a local JSON file that contains the data points that need to be added…
- `--region`: Cloud region for the index. To set the `region` attribute: * provide the…

### `update`  ⚠️ write

Update an Vertex AI index.

```bash
gcloud ai indexes update INDEX
```

- `--region`: Cloud region for the index. To set the `region` attribute: * provide the…

Flags: `--description`, `--display-name`, `--metadata-file` (+3 more: `--help`)

### `upsert-datapoints`  ⚠️ write

Upsert data points into the specified index.

```bash
gcloud ai indexes upsert-datapoints INDEX --datapoints-from-file
```

- `--datapoints-from-file`: Path to a local JSON file that contains the data points that need to be added…
- `--region`: Cloud region for the index. To set the `region` attribute: * provide the…

Flags:  (+1 more: `--help`)
