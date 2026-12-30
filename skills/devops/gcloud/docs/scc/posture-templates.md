# `gcloud scc posture-templates`

Manage Cloud Security Command Center (SCC) posture templates. Back to [index](index.md).

### `describe`

Describe a Cloud Security Command Center (SCC) posture template.

```bash
gcloud scc posture-templates describe POSTURE_TEMPLATE
gcloud scc posture-templates describe organizations/ORGANIZATION_ID/locations/global/postureTemplates/secure_by_default
gcloud scc posture-templates describe organizations/ORGANIZATION_ID/locations/global/postureTemplates/secure_by_default --revision-id=v1.0.0
```

- `--location`: ID of the location where the resource exists (for example, global). To set the…
- `--revision-id`: ID of the specific posture template revision to be described. If not…

Flags: `--organization`

### `list`

List the details of the Cloud Security Command Center (SCC) posture templates.

```bash
gcloud scc posture-templates list [PARENT]
gcloud scc posture-templates list organizations/ORGANIZATION_ID/locations/global
gcloud scc posture-templates list --organization=123 --location=global
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: The organization ID (e.g., 123) that contains the resource.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
