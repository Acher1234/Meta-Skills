# `gcloud storage intelligence-findings`

Findings for Cloud Storage usage. Back to [index](index.md).

### `describe`

Intelligence finding description.

```bash
gcloud storage intelligence-findings describe FINDING_ID
gcloud storage intelligence-findings describe 123
```

### `list`

Intelligence findings list.

```bash
gcloud storage intelligence-findings list
gcloud storage intelligence-findings list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `summarize`

Intelligence findings summary.

```bash
gcloud storage intelligence-findings summarize
gcloud storage intelligence-findings summarize --project=my-project
```

- `--project`: The project to scope the summary to.

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--resource-scope`, `--sort-by`, `--sub-folder`, `--uri`
