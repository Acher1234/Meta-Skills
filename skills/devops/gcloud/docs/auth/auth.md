# `gcloud auth`

Manage oauth2 credentials for the Google Cloud CLI. Back to [index](index.md).

### `activate-service-account`  ⚠️ write

Authorize access to Google Cloud with a service account.

```bash
gcloud auth activate-service-account [ACCOUNT_NAME] --key-file
```

- `--key-file`: Path to the private key file.

Flags: `--password-file`, `--prompt-for-password`

### `configure-docker`  ⚠️ write

Register `gcloud` as a Docker credential helper.

```bash
gcloud auth configure-docker [REGISTRIES]
```

### `list`

Lists credentialed accounts.

```bash
gcloud auth list
```

Flags: `--filter`, `--filter-account`, `--limit`, `--page-size`, `--sort-by`

### `login`  ⚠️ write

Authorize gcloud to access the Cloud Platform with Google user credentials.

```bash
gcloud auth login [ACCOUNT_NAME]
```

Flags: `--activate`, `--brief`, `--browser`, `--cred-file`, `--enable-gdrive-access`, `--force`, `--launch-browser`, `--login-config` (+1 more: `--help`)

### `print-access-token`

Print an access token for the specified account.

```bash
gcloud auth print-access-token [ACCOUNT_NAME]
gcloud auth print-access-token
```

Flags: `--lifetime`

### `print-identity-token`

Print an identity token for the specified account.

```bash
gcloud auth print-identity-token [ACCOUNT_NAME]
gcloud auth print-identity-token
gcloud auth print-identity-token foo@example.com --audiences="https://service-hash-uc.a.run.app"
```

- `--audiences`: Intended recipient of the token. Currently, only one audience can be specified.

Flags: `--include-email`, `--include-license`, `--token-format`

### `revoke`  ⚠️ write

Revoke access credentials for an account.

```bash
gcloud auth revoke [ACCOUNTS …]
```

Flags: `--all`
