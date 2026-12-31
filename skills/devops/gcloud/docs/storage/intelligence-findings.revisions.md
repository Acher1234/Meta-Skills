# `gcloud storage intelligence-findings revisions`

Historical revisions of intelligence findings. Back to [index](index.md).

### `describe`

Historical revision description of a finding.

```bash
gcloud storage intelligence-findings revisions describe REVISION_ID --finding-id
gcloud storage intelligence-findings revisions describe abc --finding-id=123
```

- `--finding-id`: The ID of the intelligence finding the revision belongs to.

### `list`

Historical revisions list of a finding.

```bash
gcloud storage intelligence-findings revisions list --finding-id
gcloud storage intelligence-findings revisions list --finding-id=123
```

- `--finding-id`: The ID of the intelligence finding to list revisions for.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
