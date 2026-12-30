# `gcloud builds`

Create and manage builds for Google Cloud Build. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel an ongoing build.

```bash
gcloud builds cancel BUILDS …
gcloud builds cancel '123-456-789'
gcloud builds cancel '123-456-789', '987-654-321'
```

- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…

### `describe`

Get information about a particular build.

```bash
gcloud builds describe BUILD
gcloud builds describe '123-456-789'
```

- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…

### `get-default-service-account`

Get the default service account for a project.

```bash
gcloud builds get-default-service-account
gcloud builds get-default-service-account
```

- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…

### `list`

List builds.

```bash
gcloud builds list
gcloud builds list
gcloud builds list --ongoing
```

- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--ongoing`: Only list builds that are currently QUEUED or WORKING.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `log`  ⚠️ write

Stream the logs for a build.

```bash
gcloud builds log BUILD
gcloud builds log --stream `123-456-789`
gcloud builds log `098-765-432`
```

- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--stream`: If a build is ongoing, stream the logs to stdout until the build completes.

### `submit`  ⚠️ write

Submit a build using Cloud Build.

```bash
gcloud builds submit [SOURCE]
gcloud builds submit  "gs://bucket/object.zip" --tag=gcr.io/my-project/image
gcloud builds submit "gs://bucket/object.zip" --config=config.yaml
```

- `--region`: The region of the Cloud Build Service to use. Must be set to a supported…
- `--tag`: The tag to use with a "docker build" image creation. Cloud Build will run a…
- `--config`: The YAML or JSON file to use as the build configuration file.

Flags: `--async`, `--default-buckets-behavior`, `--dir`, `--disk-size`, `--gcs-log-dir`, `--gcs-source-staging-dir`, `--git-source-dir`, `--git-source-revision`, `--ignore-file`, `--machine-type`, `--pack`, `--polling-interval`, `--revision`, `--service-account`, `--substitutions`, `--suppress-logs`, `--timeout`, `--worker-pool`, `--worker-release` (+2 more: `--help`)
