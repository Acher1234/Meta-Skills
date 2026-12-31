# `gcloud service-health organization-impacts`

Represents impact to assets at organizational level. Back to [index](index.md).

### `describe`

Get details of an asset impact by an event under an organization.

```bash
gcloud service-health organization-impacts describe ORGANIZATION_IMPACT
gcloud service-health organization-impacts describe my-impact --organization=123456789 --location=global
```

- `--location`: The location to use when working with Service Health resources. If not…
- `--organization`: The organization id of the organizationImpact resource. To set the…

### `list`

List assets impacted by events under an organization.

```bash
gcloud service-health organization-impacts list
gcloud service-health organization-impacts list --organization=123456789 --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: The organization id of the location resource. To set the `organization`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
