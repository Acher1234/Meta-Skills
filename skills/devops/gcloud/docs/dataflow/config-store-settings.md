# `gcloud dataflow config-store-settings`

Manage Dataflow ConfigStore settings. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Dataflow ConfigStore setting.

```bash
gcloud dataflow config-store-settings create SETTING (--disable \| --enable \| --value)
gcloud dataflow config-store-settings create SETTING_NAME --project=my-project --location=us-central1 --value="VALUE"
gcloud dataflow config-store-settings create SETTING_NAME --project=123456789 --location=us-central1 --value="VALUE"
```

- `--disable`: Disable the boolean configuration setting.
- `--enable`: Enable the boolean configuration setting.
- `--value`: String value of the configuration setting.
- `--location`: The location of the ConfigStore setting (e.g. us-central1). To set the…

Flags: `--folder`, `--organization`

### `delete`  ⚠️ write

Delete a Dataflow ConfigStore setting.

```bash
gcloud dataflow config-store-settings delete SETTING
gcloud dataflow config-store-settings delete SETTING_NAME --project=my-project --location=us-central1
gcloud dataflow config-store-settings delete SETTING_NAME --project=123456789 --location=us-central1
```

- `--location`: The location of the ConfigStore setting (e.g. us-central1). To set the…

Flags: `--folder`, `--organization`

### `describe`

Describe a Dataflow ConfigStore setting.

```bash
gcloud dataflow config-store-settings describe SETTING
gcloud dataflow config-store-settings describe SETTING_NAME --project=my-project --location=us-central1
gcloud dataflow config-store-settings describe SETTING_NAME --project=123456789 --location=us-central1
```

- `--location`: The location of the ConfigStore setting (e.g. us-central1). To set the…

Flags: `--folder`, `--organization`

### `list`

List Dataflow ConfigStore settings.

```bash
gcloud dataflow config-store-settings list
gcloud dataflow config-store-settings list --project=my-project --location=us-central1
gcloud dataflow config-store-settings list --project=123456789 --location=us-central1
```

- `--location`: The location of the ConfigStore setting (e.g. us-central1). To set the…

Flags: `--folder`, `--organization`, `--page-size`

### `resolve`  ⚠️ write

Resolve the effective value of a Dataflow ConfigStore setting.

```bash
gcloud dataflow config-store-settings resolve SETTING
gcloud dataflow config-store-settings resolve SETTING_NAME --project=my-project --location=us-central1
gcloud dataflow config-store-settings resolve SETTING_NAME --project=123456789 --location=us-central1
```

- `--location`: The location of the ConfigStore setting (e.g. us-central1). To set the…

Flags: `--folder`, `--organization`
