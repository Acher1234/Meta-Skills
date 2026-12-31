# `gcloud dataproc workflow-templates add-job`

Add Dataproc jobs to workflow template. Back to [workflow-templates.add-job](../workflow-templates.add-job.md).

### `spark`  ⚠️ write

Add a Spark job to the workflow template.

```bash
gcloud dataproc workflow-templates add-job spark JOB_ARGS --workflow-template --step-id
gcloud dataproc workflow-templates add-job spark --step-id=my-step_id --files="file1,file2" --workflow-template=my-workflow-template --region=us-central1
```

- `--step-id`: The step ID of the job in the workflow template.
- `--workflow-template`: ID of the template or fully qualified identifier for the template. To set the…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…
- `--files`: Comma separated list of files to be placed in the working directory of both…

Flags: `--archives`, `--class`, `--driver-log-levels`, `--jar`, `--jars`, `--labels`, `--properties`, `--properties-file`, `--start-after`
