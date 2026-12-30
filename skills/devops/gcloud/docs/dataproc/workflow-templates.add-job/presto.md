# `gcloud dataproc workflow-templates add-job`

Add Dataproc jobs to workflow template. Back to [workflow-templates.add-job](../workflow-templates.add-job.md).

### `presto`  ⚠️ write

Add a Presto job to the workflow template.

```bash
gcloud dataproc workflow-templates add-job presto (--execute \| --file) --workflow-template --step-id
gcloud dataproc workflow-templates add-job presto --step-id=my-step_id -e=QUERY --workflow-template=my-workflow-template --region=us-central1
```

- `--execute`: A Presto query to execute.
- `--file`: HCFS URI of file containing the Presto script to execute.
- `--step-id`: The step ID of the job in the workflow template.
- `--workflow-template`: ID of the template or fully qualified identifier for the template. To set the…
- `--region`: Dataproc region for the template. Each Dataproc region constitutes an…

Flags: `--client-tags`, `--continue-on-failure`, `--driver-log-levels`, `--labels`, `--properties`, `--properties-file`, `--query-output-format`, `--start-after`
