# `gcloud dataproc jobs submit`

Submit Dataproc jobs to execute on a cluster. Back to [jobs.submit](../jobs.submit.md).

### `spark-r`  ⚠️ write

Submit a SparkR job to a cluster.

```bash
gcloud dataproc jobs submit spark-r R_FILE JOB_ARGS (--cluster \| --cluster-labels)
```

- `--cluster`: The Dataproc cluster to submit the job to.
- `--cluster-labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…
- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--archives`, `--async`, `--bucket`, `--driver-log-levels`, `--driver-required-memory-mb`, `--driver-required-vcores`, `--files`, `--labels`, `--max-failures-per-hour`, `--max-failures-total`, `--properties`, `--properties-file`
