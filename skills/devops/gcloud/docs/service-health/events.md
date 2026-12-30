# `gcloud service-health events`

Represents events that may affect Google Cloud products. Back to [index](index.md).

### `describe`

Get details of an event affecting a project.

```bash
gcloud service-health events describe EVENT
gcloud service-health events describe my-event --project=my-project --location=global
```

- `--location`: The location to use when working with Service Health resources. If not…

### `list`

List events under a given project and location.

```bash
gcloud service-health events list
gcloud service-health events list --project=my-project --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`, `--view`
