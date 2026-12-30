# `gcloud dataproc jobs submit`

Submit Dataproc jobs to execute on a cluster. Back to [jobs.submit](../jobs.submit.md).

### `pig`  ⚠️ write

Submit a Pig job to a cluster.

```bash
gcloud dataproc jobs submit pig (--cluster \| --cluster-labels) (--execute \| --file)
```

- `--cluster`: The Dataproc cluster to submit the job to.
- `--cluster-labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…
- `--execute`: A Pig query to execute as part of the job.
- `--file`: HCFS URI of file containing Pig script to execute as the job.
- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--async`, `--bucket`, `--continue-on-failure`, `--driver-log-levels`, `--driver-required-memory-mb`, `--driver-required-vcores`, `--jars`, `--labels`, `--max-failures-per-hour`, `--max-failures-total`, `--params`, `--properties`, `--properties-file`
