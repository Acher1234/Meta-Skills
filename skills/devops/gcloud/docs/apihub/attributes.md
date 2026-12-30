# `gcloud apihub attributes`

Manage Attribute resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an Attribute.

```bash
gcloud apihub attributes create ATTRIBUTE --data-type --display-name --scope
gcloud apihub attributes create --attribute=my-attribute --display-name="My Attribute" --scope=api --data-type=string --project=my-project --location=us-central1
```

- `--display-name`: The display name of the attribute.
- `--scope`: The scope of the attribute. It represents the resource in the API Hub to which…
- `--data-type`: The type of the data of the attribute. _DATA_TYPE_ must be one of: *enum*:::…
- `--location`: The location id of the attribute resource. To set the `location` attribute: *…

Flags: `--allowed-values`, `--cardinality`, `--description`

### `delete`  ⚠️ write

Delete an Attribute.

```bash
gcloud apihub attributes delete ATTRIBUTE
gcloud apihub attributes delete my-attribute --project=my-project --location=us-central1
```

- `--location`: The location id of the attribute resource. To set the `location` attribute: *…

### `describe`

Describe an Attribute.

```bash
gcloud apihub attributes describe ATTRIBUTE
gcloud apihub attributes describe my-attribute --project=my-project --location=us-central1
```

- `--location`: The location id of the attribute resource. To set the `location` attribute: *…

### `list`

List Attributes.

```bash
gcloud apihub attributes list --location
gcloud apihub attributes list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Attribute.

```bash
gcloud apihub attributes update ATTRIBUTE
gcloud apihub attributes update my-attribute --display-name="New Display Name" --project=my-project --location=us-central1
```

- `--location`: The location id of the attribute resource. To set the `location` attribute: *…
- `--display-name`: The display name of the attribute.

Flags: `--allowed-values`, `--cardinality`, `--data-type`, `--description`, `--scope` (+3 more: `--help`)
