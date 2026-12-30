# `gcloud scc findings`

Manage Cloud SCC (Security Command Center) findings. Back to [index](index.md).

### `bulk-mute`  ⚠️ write

Bulk mute Security Command Center findings based on a filter.

```bash
gcloud scc findings bulk-mute --filter (--folder \| --organization \| --project)
gcloud scc findings bulk-mute --organization=organizations/ORGANIZATION_ID --filter="category=\"XSS_SCRIPTING\""
gcloud scc findings bulk-mute --folder=folders/FOLDER_ID --filter="category=\"XSS_SCRIPTING\""
```

- `--project`: Project (id or number) where the findings reside. Formatted as `projects/789`…
- `--organization`: Organization where the findings reside. Formatted as `organizations/123` or…
- `--filter`: Expression that identifies findings that should be muted.
- `--folder`: Folder where the findings reside. Formatted as `folders/456` or just `456`.
- `--location`: When data residency controls are enabled, this attribute specifies the…

Flags: `--mute-state`

### `create`  ⚠️ write

Create a Security Command Center finding.

```bash
gcloud scc findings create FINDING --category --event-time --resource-name
gcloud scc findings create `testFinding` --organization=123456 --source=5678
gcloud scc findings create organizations/ORGANIZATION_ID/sources/5678/findings/testFinding
```

- `--category`: Taxonomy group within findings from a given source. Example: XSS_SCRIPTING
- `--event-time`: Time at which the event took place. For example, if the finding represents an…
- `--resource-name`: Full resource name of the Google Cloud Platform resource this finding is for.
- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: (Optional) If the full resource name isn't provided e.g. organizations/123,…

Flags: `--external-uri`, `--source`, `--source-properties`, `--state`

### `export-to-bigquery`  ⚠️ write

Export Security Command Center findings to bigquery.

```bash
gcloud scc findings export-to-bigquery [PARENT] --dataset
gcloud scc findings export-to-bigquery organizations/ORGANIZATION_ID --dataset=projects/project_id/datasets/dataset_id --source=456 --location=global
```

- `--dataset`: BigQuery dataset to export findings to.
- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--source`: Source id. Defaults to all sources.

### `group`  ⚠️ write

Filter an organization or source's findings and groups them by their specified properties.

```bash
gcloud scc findings group [PARENT]
gcloud scc findings group 123456 --group-by="category"
gcloud scc findings group projects/example-project --group-by="category"
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--group-by`: Expression that defines what findings fields to use for grouping (including…

Flags: `--compare-duration`, `--filter`, `--page-size`, `--page-token`, `--read-time`, `--source`

### `list`

List an organization or source's findings.

```bash
gcloud scc findings list [PARENT]
gcloud scc findings list 123456 --filter="state=\"ACTIVE\""
gcloud scc findings list projects/abc --filter="state=\"ACTIVE\""
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--compare-duration`, `--field-mask`, `--folder`, `--limit`, `--order-by`, `--organization`, `--page-size`, `--page-token`, `--project`, `--read-time`, `--sort-by`, `--source`

### `list-marks`

List a finding's security marks.

```bash
gcloud scc findings list-marks FINDING
gcloud scc findings list-marks `testFinding` --organization=123456 --source=5678
gcloud scc findings list-marks projects/example-project/sources/5678/findings/testFinding
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: The organization ID (e.g., 123) that contains the finding.
- `--source`: Source id. Defaults to all sources.

Flags: `--filter`, `--folder`, `--limit`, `--page-size`, `--page-token`, `--project`, `--read-time`, `--sort-by`

### `set-mute`  ⚠️ write

Update a Security Command Center finding's mute state.

```bash
gcloud scc findings set-mute FINDING --mute
gcloud scc findings set-mute 789 --organization=organizations/ORGANIZATION_ID --source=456 --mute=MUTED
gcloud scc findings set-mute 789 --organization=organizations/ORGANIZATION_ID --source=456 --mute=UNMUTED
```

- `--mute`: Desired mute state of the finding. _MUTE_ must be one of: *muted*, *unmuted*,…
- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: Organization where the finding resides. Formatted as `organizations/123` or…
- `--source`: ID of the source.

Flags: `--folder`, `--project`

### `update`  ⚠️ write

Update a Security Command Center finding.

```bash
gcloud scc findings update FINDING
gcloud scc findings update `testFinding` --organization=123456 --source=5678 --state=INACTIVE
gcloud scc findings update projects/example-project/sources/5678/findings/testFinding --state=INACTIVE
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: The organization ID (e.g., 123) that contains the finding.
- `--source`: Source id. Defaults to all sources.
- `--state`: State is one of: [ACTIVE, INACTIVE]. _STATE_ must be one of: *active*,…

Flags: `--event-time`, `--external-uri`, `--folder`, `--project`, `--source-properties` (+1 more: `--help`)

### `update-marks`  ⚠️ write

Update Security Command Center finding's security marks.

```bash
gcloud scc findings update-marks FINDING
gcloud scc findings update-marks `testFinding` --organization=123456 --source=5678 --security-marks="key1=v1" --update-mask="marks.markKey1"
gcloud scc findings update-marks projects/example-project/sources/5678/findings/testFinding --security-marks="key1=v1,key2=v2"
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: The organization ID (e.g., 123) that contains the finding.
- `--source`: Source id. Defaults to all sources.
- `--security-marks`: SecurityMarks resource to be passed as the request body. It's a key=value pair…
- `--update-mask`: Use update-mask if you want to selectively update marks represented by…

Flags: `--folder`, `--project`, `--start-time`
