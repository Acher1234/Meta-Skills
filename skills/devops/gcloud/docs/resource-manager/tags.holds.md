# `gcloud resource-manager tags holds`

Create and manipulate TagHolds. Back to [index](index.md).

### `create`  ⚠️ write

Create a TagHold resource.

```bash
gcloud resource-manager tags holds create PARENT --holder
gcloud resource-manager tags holds create tagValues/123 --holder=cloud-resource-holder --origin=creator-origin --help-link=www.example.help.link.com --location=us-central1-a
gcloud resource-manager tags holds create 789/env/test --holder=cloud-resource-holder
```

- `--holder`: The name of the resource where the TagValue is being used. Must be less than…
- `--location`: Region or zone where the TagHold will be stored. If not provided, the TagHold…
- `--origin`: An optional string representing the origin of this request. This field should…
- `--help-link`: A URL where an end user can learn more about removing this hold.

### `delete`  ⚠️ write

Delete a TagHold.

```bash
gcloud resource-manager tags holds delete TAG_HOLD_NAME
gcloud resource-manager tags holds delete tagValue/111/tagHolds/abc-123-def --location=us-central1-a
```

- `--location`: Region where the TagHold is stored. If not provided, the API will attempt to…

### `list`

List TagHolds under the specified TagValue.

```bash
gcloud resource-manager tags holds list PARENT
gcloud resource-manager tags holds list tagValues/456 --location=us-central1-a
gcloud resource-manager tags holds list tagValues/456 --holder=cloud-holder-resource --origin=creator-origin
```

- `--location`: Region where the matching TagHolds are stored. If not provided, the API will…
- `--holder`: The holder field of the TagHold to match exactly. If not provided, the API…
- `--origin`: The origin field of the TagHold to match exactly. If not provided, the API…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
