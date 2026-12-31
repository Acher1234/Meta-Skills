# `gcloud apphub service-projects`

Manage App Hub Service Projects. Back to [index](index.md).

### `add`  ⚠️ write

Add an Apphub service project.

```bash
gcloud apphub service-projects add SERVICE_PROJECT
gcloud apphub service-projects add my-service-project --project=my-host-project
```

- `--location`: Location of the ServiceProjectAttachment. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Describe an Apphub service project.

```bash
gcloud apphub service-projects describe SERVICE_PROJECT
gcloud apphub service-projects describe my-service-project --project=my-host-project
```

- `--location`: Location of the ServiceProjectAttachment. To set the `location` attribute: *…

### `detach`  ⚠️ write

Detach an Apphub service project.

```bash
gcloud apphub service-projects detach
gcloud apphub service-projects detach --project=my-service-project
```

### `list`

List Apphub service projects.

```bash
gcloud apphub service-projects list
gcloud apphub service-projects list --project=my-host-project
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `lookup`

Lookup an Apphub service project.

```bash
gcloud apphub service-projects lookup
gcloud apphub service-projects lookup --project=my-service-project
```

### `remove`  ⚠️ write

Remove an Apphub service project.

```bash
gcloud apphub service-projects remove SERVICE_PROJECT
gcloud apphub service-projects remove my-service-project --project=my-host-project
```

- `--location`: Location of the ServiceProjectAttachment. To set the `location` attribute: *…

Flags: `--async`
