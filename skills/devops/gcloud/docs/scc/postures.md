# `gcloud scc postures`

Manage Cloud Security Command Center (SCC) postures. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud Security Command Center (SCC) posture.

```bash
gcloud scc postures create POSTURE --posture-from-file
gcloud scc postures create organizations/ORGANIZATION_ID/locations/global/postures/posture-foo-1 --posture-from-file=posture.yaml
```

- `--posture-from-file`: YAML file containing the body of the posture to be created. Use a full or…
- `--location`: ID of the location where the resource exists (for example, global). To set the…

Flags: `--async`, `--organization`

### `delete`  ⚠️ write

Delete a Cloud Security Command Center (SCC) posture.

```bash
gcloud scc postures delete POSTURE
gcloud scc postures delete organizations/ORGANIZATION_ID/locations/global/postures/posture-foo-1
gcloud scc postures delete organizations/ORGANIZATION_ID/locations/global/postures/posture-foo-1 --etag=ABcdO1Rf5clu7Yhlkwgelo7Vl4tiqd7Sy5iI5SdkSVU
```

- `--location`: ID of the location where the resource exists (for example, global). To set the…
- `--etag`: Etag is an optional flag. If the provided Etag doesn't match the server…

Flags: `--async`, `--organization`

### `describe`

Describe a Cloud Security Command Center (SCC) posture.

```bash
gcloud scc postures describe POSTURE
gcloud scc postures describe organizations/ORGANIZATION_ID/locations/global/postures/posture-foo-1
gcloud scc postures describe organizations/ORGANIZATION_ID/locations/global/postures/posture-foo-1 --revision-id=abcdefg
```

- `--location`: ID of the location where the resource exists (for example, global). To set the…
- `--revision-id`: ID of the specific posture revision to described. If not specified, latest…

Flags: `--organization`

### `extract`  ⚠️ write

Extract a Cloud Security Command Center (SCC) posture from a workload.

```bash
gcloud scc postures extract POSTURE --workload
gcloud scc postures extract organizations/ORGANIZATION_ID/locations/global/postures/posture-foo-1 --workload=projects/456
```

- `--workload`: Workload from where policies has to be extracted into a posture. It can be in…
- `--location`: ID of the location where the resource exists (for example, global). To set the…

Flags: `--async`, `--organization`

### `list`

Lists all the Cloud Security Command Center postures for an organization.

```bash
gcloud scc postures list [PARENT]
gcloud scc postures list organizations/ORGANIZATION_ID/locations/global
gcloud scc postures list --organization=123 --location=global
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: The organization ID (e.g., 123) that contains the resource.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-revisions`

List the revisions of a Cloud Security Command Center (SCC) posture.

```bash
gcloud scc postures list-revisions POSTURE
gcloud scc postures list-revisions organizations/ORGANIZATION_ID/locations/global/postures/posture123
```

- `--location`: ID of the location where the resource exists (for example, global). To set the…

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update the given Cloud Security Command Center (SCC) posture.

```bash
gcloud scc postures update POSTURE --posture-from-file --revision-id
gcloud scc postures update organizations/ORGANIZATION_ID/locations/global/postures/foo-posture --posture-from-file=update_posture.yaml --revision-id=abcdefgh update_mask=state
gcloud scc postures update organizations/ORGANIZATION_ID/locations/global/postures/foo-posture --posture-from-file=update_posture.yaml --revision-id=abcdefgh update_mask=description,policy_sets
```

- `--posture-from-file`: Path of the file containing the details of the field to be updated. Contents…
- `--revision-id`: Revision ID of the posture to be updated. The same revision ID will be updated…
- `--location`: ID of the location where the resource exists (for example, global). To set the…

Flags: `--async`, `--organization` (+1 more: `--help`)
