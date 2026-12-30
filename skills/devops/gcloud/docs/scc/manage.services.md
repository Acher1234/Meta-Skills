# `gcloud scc manage services`

Manage Cloud SCC (Security Command Center) services. Back to [index](index.md).

### `describe`

Get the details of a Security Command Center service.

```bash
gcloud scc manage services describe SERVICE_NAME (--folder \| --organization \| --parent \| --project)
```

- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…
- `--project`: Project associated with the custom module.

Flags: `--filter-modules`

### `list`

List the details of Security Command Center services.

```bash
gcloud scc manage services list (--folder \| --organization \| --parent \| --project)
```

- `--folder`: Folder associated with the Security Center service.
- `--organization`: Organization associated with the Security Center service.
- `--parent`: Parent associated with the Security Center service. Can be one of…
- `--project`: Project associated with the Security Center service.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Security Command Center service.

```bash
gcloud scc manage services update SERVICE_NAME (--folder \| --organization \| --parent \| --project)
```

- `--folder`: Folder associated with the custom module.
- `--organization`: Organization associated with the custom module.
- `--parent`: Parent associated with the custom module. Can be one of organizations/<id>,…
- `--project`: Project associated with the custom module.

Flags: `--enablement-state`, `--module-config-file`, `--validate-only`
