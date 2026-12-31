# `gcloud dataproc jobs submit`

Submit Dataproc jobs to execute on a cluster. Back to [jobs.submit](../jobs.submit.md).

### `presto`  ⚠️ write

Submit a Presto job to a cluster.

```bash
gcloud dataproc jobs submit presto (--cluster \| --cluster-labels) (--execute \| --file)
```

- `--cluster`: The Dataproc cluster to submit the job to.
- `--cluster-labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…
- `--execute`: A Presto query to execute.
- `--file`: HCFS URI of file containing the Presto script to execute.
- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--async`, `--bucket`, `--client-tags`, `--continue-on-failure`, `--driver-log-levels`, `--driver-required-memory-mb`, `--driver-required-vcores`, `--labels`, `--max-failures-per-hour`, `--max-failures-total`, `--properties`, `--properties-file`, `--query-output-format`
