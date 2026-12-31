# `gcloud dataproc jobs submit`

Submit Dataproc jobs to execute on a cluster. Back to [jobs.submit](../jobs.submit.md).

### `hadoop`  ⚠️ write

Submit a Hadoop job to a cluster.

```bash
gcloud dataproc jobs submit hadoop JOB_ARGS (--class \| --jar) (--cluster \| --cluster-labels)
```

- `--class`: The class containing the main method of the driver. Must be in a provided jar…
- `--cluster`: The Dataproc cluster to submit the job to.
- `--cluster-labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…
- `--jar`: The HCFS URI of jar file containing the driver jar.
- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--archives`, `--async`, `--bucket`, `--driver-log-levels`, `--driver-required-memory-mb`, `--driver-required-vcores`, `--files`, `--jars`, `--labels`, `--max-failures-per-hour`, `--max-failures-total`, `--properties`, `--properties-file`
