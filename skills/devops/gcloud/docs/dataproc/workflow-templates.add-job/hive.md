# `gcloud dataproc workflow-templates add-job`

Add Dataproc jobs to workflow template. Back to [workflow-templates.add-job](../workflow-templates.add-job.md).

### `hive`  ⚠️ write

Add a Hive job to the workflow template.

```bash
gcloud dataproc workflow-templates add-job hive (--execute \| --file) --workflow-template --step-id
gcloud dataproc workflow-templates add-job hive --step-id=my-step_id -e=QUERY --workflow-template=my-workflow-template --region=us-central1
```

- `--execute`: A Hive query to execute as part of the job.
- `--file`: HCFS URI of file containing Hive script to execute as the job.
- `--step-id`: The step ID of the job in the workflow template.
- `--workflow-template`: ID of the template or fully qualified identifier for the template. To set the…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

Flags: `--continue-on-failure`, `--jars`, `--labels`, `--params`, `--properties`, `--properties-file`, `--start-after`
