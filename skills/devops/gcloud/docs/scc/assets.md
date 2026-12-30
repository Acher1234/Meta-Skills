# `gcloud scc assets`

Manage Cloud SCC (Security Command Center) assets. Back to [index](index.md).

### `describe`

*(DEPRECATED)* Describe an asset given its resource name or asset id.

```bash
gcloud scc assets describe [PARENT] (--asset \| --resource-name)
gcloud scc assets describe 123456 --resource-name="//storage.googleapis.com/my-bucket"
gcloud scc assets describe 123456 --asset=5678
```

- `--resource-name`: Asset's resource name. Full resource name of the Google Cloud Platform…
- `--asset`: Cloud SCC specific asset. It's derived from the the asset's relative resource…

### `get-parent`

*(DEPRECATED)* Get the Parent for an asset given its resource name or asset id.

```bash
gcloud scc assets get-parent [ORGANIZATION] (--asset \| --resource-name)
gcloud scc assets get-parent 123456 --resource-name="//storage.googleapis.com/my-bucket"
gcloud scc assets get-parent 123456 --asset=5678
```

- `--resource-name`: Asset's resource name. Full resource name of the Google Cloud Platform…
- `--asset`: Cloud SCC specific asset. It's derived from the the asset's relative resource…

### `get-project`

*(DEPRECATED)* Get the Project for an asset given its resource name or asset id.

```bash
gcloud scc assets get-project [ORGANIZATION] (--asset \| --resource-name)
gcloud scc assets get-project 123456 --resource-name="//storage.googleapis.com/my-bucket"
gcloud scc assets get-project 123456 --asset=5678
```

- `--resource-name`: Asset's resource name. Full resource name of the Google Cloud Platform…
- `--asset`: Cloud SCC specific asset. It's derived from the the asset's relative resource…

### `group`  ⚠️ write

*(DEPRECATED)* Filter an organization's assets and groups them by their specified properties.

```bash
gcloud scc assets group [PARENT]
gcloud scc assets group 123456 --group-by="security_center_properties.resource_type"
gcloud scc assets group projects/example-project --group-by="security_center_properties.resource_type"
```

- `--group-by`: Expression that defines what asset fields to use for grouping (including…

Flags: `--compare-duration`, `--filter`, `--page-size`, `--page-token`, `--read-time`

### `list`

*(DEPRECATED)* List Cloud Security Command Center assets.

```bash
gcloud scc assets list [PARENT]
gcloud scc assets list 123456
gcloud scc assets list projects/example-project
```

Flags: `--compare-duration`, `--field-mask`, `--filter`, `--limit`, `--order-by`, `--page-size`, `--page-token`, `--read-time`, `--sort-by`

### `list-marks`

*(DEPRECATED)* List an assets's security marks.

```bash
gcloud scc assets list-marks ASSET
gcloud scc assets list-marks 8910 --organization=123456
gcloud scc assets list-marks projects/example-project/assets/8910 --organization=123456
```

- `--organization`: (Optional) If the full resource name isn't provided e.g. organizations/123,…

Flags: `--filter`, `--limit`, `--page-size`, `--page-token`, `--read-time`, `--sort-by`

### `run-discovery`  ⚠️ write

*(DEPRECATED)* Scan an organization for new/modified/deleted assets.

```bash
gcloud scc assets run-discovery [ORGANIZATION]
gcloud scc assets run-discovery 123456
```

### `update-marks`  ⚠️ write

Update Cloud Security Command Center asset's security marks.

```bash
gcloud scc assets update-marks ASSET
gcloud scc assets update-marks 5678 --organization=123456 --security-marks="key1=val1.1" --update-mask="marks.key1"
gcloud scc assets update-marks 5678 --organization=123456 --security-marks="key1=updatedVal"
```

- `--organization`: (Optional) If the full resource name isn't provided e.g. organizations/123,…
- `--security-marks`: SecurityMarks resource to be passed as the request body. It's a key=value pair…
- `--update-mask`: Use update-mask if you want to selectively update marks represented by…

Flags: `--start-time`
