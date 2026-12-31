# `gcloud app`

Manage your App Engine deployments. Back to [index](index.md).

### `browse`

Open the current app in a web browser.

```bash
gcloud app browse
gcloud app browse
gcloud app browse --service="myService"
```

- `--service`: The service that should be opened. If not specified, use the default service.…

Flags: `--launch-browser`, `--version`

### `create`  ⚠️ write

Create an App Engine app within the current Google Cloud Project.

```bash
gcloud app create
gcloud app create
gcloud app create --region=us-central
```

- `--region`: The region to create the app within. Use `gcloud app regions list` to list…

Flags: `--service-account`, `--ssl-policy`

### `deploy`  ⚠️ write

Deploy the local code and/or configuration of your app to App Engine.

```bash
gcloud app deploy [DEPLOYABLES …]
gcloud app deploy ~/my_app/app.yaml
gcloud app deploy ~/my_app/WEB-INF/appengine-web.xml
```

Flags: `--appyaml`, `--bucket`, `--cache`, `--ignore-file`, `--image-url`, `--promote`, `--service-account`, `--stop-previous-version`, `--version`

### `describe`

Display all data about an existing service.

```bash
gcloud app describe
gcloud app describe
```

### `open-console`  ⚠️ write

Open the App Engine dashboard, or log viewer, in a web browser.

```bash
gcloud app open-console
gcloud app open-console
gcloud app open-console --service="myService"
```

- `--service`: The service to consider. If not specified, use the default service.

Flags: `--logs`, `--version`

### `update`  ⚠️ write

Updates an App Engine application.

```bash
gcloud app update
gcloud app update --split-health-checks
gcloud app update --service-account=SERVICE_ACCOUNT
```

- `--split-health-checks`: Enables/disables split health checks by default on new deployments. Use…
- `--service-account`: The app-level default service account to update the app with.

Flags: `--ssl-policy`
