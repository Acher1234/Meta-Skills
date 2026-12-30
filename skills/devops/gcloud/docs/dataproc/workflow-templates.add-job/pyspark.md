# `gcloud dataproc workflow-templates add-job`

Add Dataproc jobs to workflow template. Back to [workflow-templates.add-job](../workflow-templates.add-job.md).

### `pyspark`  ⚠️ write

Add a PySpark job to the workflow template.

```bash
gcloud dataproc workflow-templates add-job pyspark PY_FILE JOB_ARGS --workflow-template --step-id
gcloud dataproc workflow-templates add-job pyspark --step-id=my-step_id --archives="archive1.tgz,archive2.zip" --workflow-template=my-workflow-template --region=us-central1
```

- `--step-id`: The step ID of the job in the workflow template.
- `--workflow-template`: ID of the template or fully qualified identifier for the template. To set the…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…
- `--archives`: Comma separated list of archives to be extracted into the working directory of…

Flags: `--driver-log-levels`, `--files`, `--jars`, `--labels`, `--properties`, `--properties-file`, `--py-files`, `--start-after`
