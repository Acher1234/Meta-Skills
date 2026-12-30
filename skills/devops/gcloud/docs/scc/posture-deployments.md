# `gcloud scc posture-deployments`

Manage Cloud Security Command Center (SCC) posture deployments. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud Security Command Center (SCC) posture deployment.

```bash
gcloud scc posture-deployments create POSTURE_DEPLOYMENT --posture-name --posture-revision-id --target-resource
gcloud scc posture-deployments create organizations/ORGANIZATION_ID/locations/global/postureDeployments/posture-deployment-foo-1 --posture-name=organizations/ORGANIZATION_ID/locations/global/foo-posture --posture-revision-id=foo-posture-revision-id --target-resource=projects/456
```

- `--posture-name`: Posture that needs to be deployed. Format:…
- `--posture-revision-id`: Posture revision that needs to be deployed.
- `--target-resource`: Name of the workload on which posture deployment is to be created. It could be…
- `--location`: ID of the location where the resource exists (for example, global). To set the…

Flags: `--async`, `--description`, `--organization`

### `delete`  ⚠️ write

Delete a Cloud Security Command Center (SCC) posture deployment.

```bash
gcloud scc posture-deployments delete POSTURE_DEPLOYMENT
gcloud scc posture-deployments delete organizations/ORGANIZATION_ID/locations/global/postureDeployments/posture-deployment-foo
gcloud scc posture-deployments delete organizations/ORGANIZATION_ID/locations/global/postureDeployments/posture-deployment-foo --etag=ABcdO1Rf5clu7Yhlkwgelo7Vl4tiqd7Sy5iI5SdkSVU
```

- `--location`: ID of the location where the resource exists (for example, global). To set the…
- `--etag`: Etag is an optional flag. If the provided Etag doesn't match the server…

Flags: `--async`, `--organization`

### `describe`

Describe a Cloud Security Command Center (SCC) posture deployment.

```bash
gcloud scc posture-deployments describe POSTURE_DEPLOYMENT
gcloud scc posture-deployments describe organizations/ORGANIZATION_ID/locations/global/postureDeployments/posture-deployment-foo-1 or, run: $ gcloud scc posture-deployments describe posture-deployment-foo-1 --organization=123 --location=global
```

- `--location`: ID of the location where the resource exists (for example, global). To set the…
- `--organization`: ID of the organization which is the parent of the resource. To set the…

### `list`

List the details of the Cloud Security Command Center (SCC) posture deployments.

```bash
gcloud scc posture-deployments list [PARENT]
gcloud scc posture-deployments list organizations/ORGANIZATION_ID/locations/global
gcloud scc posture-deployments list --organization=123 --location=global
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: The organization ID (e.g., 123) that contains the resource.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update the given Cloud Security Command Center (SCC) posture deployment.

```bash
gcloud scc posture-deployments update POSTURE_DEPLOYMENT
gcloud scc posture-deployments update organizations/ORGANIZATION_ID/locations/global/postureDeployments/foo-posture-deployment --update-mask=description --description="updated-description"
gcloud scc posture-deployments update organizations/ORGANIZATION_ID/locations/global/postureDeployments/foo-posture-deployment --update-mask=posture_id,posture_revision-id --posture-id=foo-posture --posture-revision-id=abcdefgh
```

- `--location`: ID of the location where the resource exists (for example, global). To set the…
- `--update-mask`: Comma-separated string containing list of fields to be updated.
- `--description`: Updated description of posture deployment.
- `--posture-id`: Relative name of the posture to be updated, like…
- `--posture-revision-id`: Revision ID of the posture to be updated.

Flags: `--async`, `--etag`, `--organization`
