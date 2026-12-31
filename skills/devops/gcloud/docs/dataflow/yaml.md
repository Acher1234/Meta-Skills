# `gcloud dataflow yaml`

A group of subcommands for launching Beam YAML jobs on Dataflow. Back to [index](index.md).

### `run`  ⚠️ write

Runs a job from the specified path.

```bash
gcloud dataflow yaml run JOB_NAME (--yaml-pipeline \| --yaml-pipeline-file)
gcloud dataflow yaml run my-job --yaml-pipeline-file=gs://yaml-path --region=europe-west1
```

- `--yaml-pipeline`: Inline definition of the YAML pipeline to run.
- `--yaml-pipeline-file`: Path of a file defining the YAML pipeline to run. (Must be a local file or a…
- `--region`: Region ID of the job's regional endpoint. Defaults to 'us-central1'.

Flags: `--additional-experiments`, `--additional-pipeline-options`, `--additional-user-labels`, `--dataflow-kms-key`, `--disable-public-ips`, `--enable-streaming-engine`, `--jinja-variables`, `--launcher-machine-type`, `--max-workers`, `--network`, `--num-workers`, `--pipeline-options`, `--service-account-email`, `--staging-location`, `--subnetwork`, `--temp-location`, `--template-file-gcs-location`, `--transform-name-mappings`, `--update`, `--worker-machine-type`
