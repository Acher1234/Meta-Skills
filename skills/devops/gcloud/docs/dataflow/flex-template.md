# `gcloud dataflow flex-template`

A group of subcommands for working with Dataflow flex template. Back to [index](index.md).

### `build`  ⚠️ write

Builds a flex template file from the specified parameters.

```bash
gcloud dataflow flex-template build TEMPLATE_FILE_GCS_PATH (--image) --sdk-language
gcloud dataflow flex-template build gs://template-file-gcs-path --image=gcr://image-path               --metadata-file=/local/path/to/metadata.json --sdk-language=JAVA
gcloud dataflow flex-template build gs://template-file-gcs-path               --image=private.registry.com:3000/image-path               --image-repository-username-secret-id="projects/test-project/secrets/username-secret" --image-repository-password-secret-id="projects/test-project/secrets/password-secret/versions/latest" --metadata-file=metadata.json --sdk-language=JAVA
```

- `--image`: Path to the any image registry location of the prebuilt flex template image.
- `--sdk-language`: SDK language of the flex template job. _SDK_LANGUAGE_ must be one of: *JAVA*,…
- `--metadata-file`: Local path to the metadata json file for the flex template. Use a full or…
- `--image-repository-username-secret-id`: Secret Manager secret id for the username to authenticate to private registry.…
- `--image-repository-password-secret-id`: Secret Manager secret id for the password to authenticate to private registry.…

Flags: `--additional-experiments`, `--additional-user-labels`, `--cloud-build-service-account`, `--cloud-build-worker-pool`, `--dataflow-kms-key`, `--disable-public-ips`, `--enable-streaming-engine`, `--env`, `--flex-template-base-image`, `--gcs-log-dir`, `--go-binary-path`, `--image-gcr-path`, `--image-repository-cert-path`, `--jar`, `--max-workers`, `--network`, `--num-workers`, `--print-only`, `--py-path`, `--service-account-email` (+8 more: `--help`)

### `run`  ⚠️ write

Runs a job from the specified path.

```bash
gcloud dataflow flex-template run JOB_NAME --template-file-gcs-location
gcloud dataflow flex-template run my-job --template-file-gcs-location=gs://flex-template-path --region=europe-west1 --parameters=input="gs://input",output="gs://output-path" --max-workers=5
```

- `--template-file-gcs-location`: Google Cloud Storage location of the flex template to run. (Must be a URL…
- `--region`: Region ID of the job's regional endpoint. Defaults to 'us-central1'.
- `--parameters`: Parameters to pass to the job. For information about specifying an alternative…
- `--max-workers`: Maximum number of workers to run.

Flags: `--additional-experiments`, `--additional-pipeline-options`, `--additional-user-labels`, `--dataflow-kms-key`, `--disable-public-ips`, `--enable-streaming-engine`, `--enable-turnkey-alerts`, `--flexrs-goal`, `--launcher-machine-type`, `--launcher-vm-timeout-secs`, `--network`, `--num-workers`, `--service-account-email`, `--staging-location`, `--subnetwork`, `--temp-location`, `--transform-name-mappings`, `--update`, `--worker-machine-type`, `--worker-region` (+1 more: `--help`)
