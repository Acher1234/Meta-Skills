# `gcloud sql`

Create and manage Google Cloud SQL databases. Back to [index](index.md).

### `connect`  ⚠️ write

Connects to a Cloud SQL instance.

```bash
gcloud sql connect INSTANCE
gcloud sql connect my-instance --user=root
```

- `--user`: Cloud SQL instance user to connect as.

Flags: `--auto-iam-authn`, `--auto-ip`, `--database`, `--debug-logs`, `--port`, `--private-ip`, `--psc`, `--run-connection-test`, `--skip-ssl`

### `generate-login-token`  ⚠️ write

Generate an IAM login token for Cloud SQL.

```bash
gcloud sql generate-login-token
gcloud sql generate-login-token
gcloud sql generate-login-token --application-default-credential
```

- `--application-default-credential`: Use application default credentials to generate the login token.

Flags: `--instance`

### `reschedule-maintenance`  ⚠️ write

Reschedule a Cloud SQL instance's maintenance.

```bash
gcloud sql reschedule-maintenance INSTANCE --reschedule-type
gcloud sql reschedule-maintenance my-instance --reschedule-type=IMMEDIATE
gcloud sql reschedule-maintenance my-instance --reschedule-type=NEXT_AVAILABLE_WINDOW
```

- `--reschedule-type`: The type of reschedule operation to perform. _RESCHEDULE_TYPE_ must be one of:…

Flags: `--schedule-time`
