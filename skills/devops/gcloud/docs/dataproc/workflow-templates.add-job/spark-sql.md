# `gcloud dataproc workflow-templates add-job`

Add Dataproc jobs to workflow template. Back to [workflow-templates.add-job](../workflow-templates.add-job.md).

### `spark-sql`  ⚠️ write

Add a SparkSql job to the workflow template.

```bash
gcloud dataproc workflow-templates add-job spark-sql (--execute \| --file) --workflow-template --step-id
gcloud dataproc workflow-templates add-job spark-sql --step-id=my-step_id -e=QUERY --workflow-template=my-workflow-template --region=us-central1
```

- `--execute`: A Spark SQL query to execute as part of the job.
- `--file`: HCFS URI of file containing Spark SQL script to execute as the job.
- `--step-id`: The step ID of the job in the workflow template.
- `--workflow-template`: ID of the template or fully qualified identifier for the template. To set the…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

Flags: `--driver-log-levels`, `--jars`, `--labels`, `--params`, `--properties`, `--properties-file`, `--start-after`
