# `gcloud dataproc jobs submit`

Submit Dataproc jobs to execute on a cluster. Back to [jobs.submit](../jobs.submit.md).

### `spark-sql`  ⚠️ write

Submit a Spark SQL job to a cluster.

```bash
gcloud dataproc jobs submit spark-sql (--cluster \| --cluster-labels) (--execute \| --file)
```

- `--cluster`: The Dataproc cluster to submit the job to.
- `--cluster-labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…
- `--execute`: A Spark SQL query to execute as part of the job.
- `--file`: HCFS URI of file containing Spark SQL script to execute as the job.
- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--async`, `--bucket`, `--driver-log-levels`, `--driver-required-memory-mb`, `--driver-required-vcores`, `--jars`, `--labels`, `--max-failures-per-hour`, `--max-failures-total`, `--params`, `--properties`, `--properties-file`
