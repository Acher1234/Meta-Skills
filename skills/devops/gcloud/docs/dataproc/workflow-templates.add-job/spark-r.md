# `gcloud dataproc workflow-templates add-job`

Add Dataproc jobs to workflow template. Back to [workflow-templates.add-job](../workflow-templates.add-job.md).

### `spark-r`  ⚠️ write

Add a SparkR job to the workflow template.

```bash
gcloud dataproc workflow-templates add-job spark-r R_FILE JOB_ARGS --workflow-template --step-id
gcloud dataproc workflow-templates add-job spark-r test.r --step-id=my-step_id --workflow-template=my-workflow-template --region=us-central1
```

- `--step-id`: The step ID of the job in the workflow template.
- `--workflow-template`: ID of the template or fully qualified identifier for the template. To set the…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

Flags: `--archives`, `--driver-log-levels`, `--files`, `--labels`, `--properties`, `--properties-file`, `--start-after`
