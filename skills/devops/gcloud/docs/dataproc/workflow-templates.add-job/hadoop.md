# `gcloud dataproc workflow-templates add-job`

Add Dataproc jobs to workflow template. Back to [workflow-templates.add-job](../workflow-templates.add-job.md).

### `hadoop`  ⚠️ write

Add a hadoop job to the workflow template.

```bash
gcloud dataproc workflow-templates add-job hadoop JOB_ARGS (--class \| --jar) --workflow-template --step-id
gcloud dataproc workflow-templates add-job hadoop --step-id=my-step_id --class=my-class --jar=my-jar.jar --workflow-template=my-workflow-template --region=us-central1
```

- `--step-id`: The step ID of the job in the workflow template.
- `--class`: The class containing the main method of the driver. Must be in a provided jar…
- `--jar`: The HCFS URI of jar file containing the driver jar.
- `--workflow-template`: ID of the template or fully qualified identifier for the template. To set the…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

Flags: `--archives`, `--driver-log-levels`, `--files`, `--jars`, `--labels`, `--properties`, `--properties-file`, `--start-after`
