# `gcloud service-health organization-events`

Represents events that may affect products used across the organization. Back to [index](index.md).

### `describe`

Get details of an event affecting an organization.

```bash
gcloud service-health organization-events describe ORGANIZATION_EVENT
gcloud service-health organization-events describe my-event --organization=123456789 --location=global
```

- `--location`: The location to use when working with Service Health resources. If not…
- `--organization`: The organization id of the organizationEvent resource. To set the…

### `list`

List events under a given organization and location.

```bash
gcloud service-health organization-events list
gcloud service-health organization-events list --organization=123456789 --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: The organization id of the location resource. To set the `organization`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`, `--view`
