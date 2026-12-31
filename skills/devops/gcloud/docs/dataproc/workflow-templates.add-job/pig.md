# `gcloud dataproc workflow-templates add-job`

Add Dataproc jobs to workflow template. Back to [workflow-templates.add-job](../workflow-templates.add-job.md).

### `pig`  ⚠️ write

Add a Pig job to the workflow template.

```bash
gcloud dataproc workflow-templates add-job pig (--execute \| --file) --workflow-template --step-id
gcloud dataproc workflow-templates add-job pig --step-id=my-step_id -e=QUERY --workflow-template=my-workflow-template --region=us-central1
```

- `--execute`: A Pig query to execute as part of the job.
- `--file`: HCFS URI of file containing Pig script to execute as the job.
- `--step-id`: The step ID of the job in the workflow template.
- `--workflow-template`: ID of the template or fully qualified identifier for the template. To set the…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

Flags: `--continue-on-failure`, `--driver-log-levels`, `--jars`, `--labels`, `--params`, `--properties`, `--properties-file`, `--start-after`
