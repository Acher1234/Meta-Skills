# `gcloud quotas adjuster settings`

The command group for Cloud Quotas AdjusterSettings. Back to [index](index.md).

### `describe`

Gets details of the QuotaAdjusterSettings for a resource container.

```bash
gcloud quotas adjuster settings describe (--folder \| --organization \| --project)
```

- `--folder`: Folder of the container id.
- `--organization`: Organization of the container id.
- `--project`: Project of the container id.

### `update`  ⚠️ write

Update the QuotaAdjusterSettings of a resource container.

```bash
gcloud quotas adjuster settings update --enablement (--folder \| --organization \| --project)
```

- `--enablement`: Enablement state of the QuotaAdjusterSettings. _ENABLEMENT_ must be one of:…
- `--folder`: Folder of the container id.
- `--organization`: Organization of the container id.
- `--project`: Project of the container id.

Flags: `--validate-only`
