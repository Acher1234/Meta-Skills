# `gcloud gemini release-channel-settings`

Manage Release Channel Setting resources. Back to [index](index.md).

### `create`  ⚠️ write

Create releaseChannelSettings.

```bash
gcloud gemini release-channel-settings create RELEASE_CHANNEL_SETTING
gcloud gemini release-channel-settings create
```

- `--location`: The location id of the releaseChannelSetting resource. To set the `location`…

Flags: `--labels`, `--release-channel`, `--request-id`

### `delete`  ⚠️ write

Delete releaseChannelSettings.

```bash
gcloud gemini release-channel-settings delete RELEASE_CHANNEL_SETTING
gcloud gemini release-channel-settings delete
```

- `--location`: The location id of the releaseChannelSetting resource. To set the `location`…

Flags: `--request-id`

### `describe`

Describe releaseChannelSettings.

```bash
gcloud gemini release-channel-settings describe RELEASE_CHANNEL_SETTING
gcloud gemini release-channel-settings describe
```

- `--location`: The location id of the releaseChannelSetting resource. To set the `location`…

### `list`

List releaseChannelSettings.

```bash
gcloud gemini release-channel-settings list --location
gcloud gemini release-channel-settings list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update releaseChannelSettings.

```bash
gcloud gemini release-channel-settings update RELEASE_CHANNEL_SETTING
gcloud gemini release-channel-settings update
```

- `--location`: The location id of the releaseChannelSetting resource. To set the `location`…

Flags: `--labels`, `--release-channel`, `--request-id` (+3 more: `--help`)
