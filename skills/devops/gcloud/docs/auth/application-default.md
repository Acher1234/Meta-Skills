# `gcloud auth application-default`

Manage your active Application Default Credentials. Back to [index](index.md).

### `login`  ⚠️ write

Acquire new user credentials to use for Application Default Credentials.

```bash
gcloud auth application-default login [ACCOUNT_NAME]
gcloud auth application-default login
gcloud auth application-default login --client-id-file=clientid.json
```

- `--client-id-file`: A file containing your own client id to use to login. If --client-id-file is…

Flags: `--browser`, `--disable-quota-project`, `--launch-browser`, `--login-config`, `--scopes`

### `print-access-token`

Print an access token for your current Application Default Credentials.

```bash
gcloud auth application-default print-access-token
```

Flags: `--lifetime`, `--scopes`

### `revoke`  ⚠️ write

Revoke previously generated Application Default Credentials.

```bash
gcloud auth application-default revoke
```

### `set-quota-project`  ⚠️ write

Update or add a quota project in application default credentials (ADC).

```bash
gcloud auth application-default set-quota-project QUOTA_PROJECT_ID
```
