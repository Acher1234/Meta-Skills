# `gcloud dataproc jobs submit`

Submit Dataproc jobs to execute on a cluster. Back to [jobs.submit](../jobs.submit.md).

### `flink`  ⚠️ write

Submit a Flink job to a cluster.

```bash
gcloud dataproc jobs submit flink JOB_ARGS (--class \| --jar) (--cluster \| --cluster-labels)
```

- `--class`: The class containing the main method of the driver. Must be in a provided jar…
- `--cluster`: The Dataproc cluster to submit the job to.
- `--cluster-labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…
- `--jar`: The HCFS URI of jar file containing the driver jar.
- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--async`, `--bucket`, `--driver-log-levels`, `--driver-required-memory-mb`, `--driver-required-vcores`, `--jars`, `--labels`, `--max-failures-per-hour`, `--max-failures-total`, `--properties`, `--properties-file`, `--savepoint`
