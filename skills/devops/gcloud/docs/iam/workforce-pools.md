# `gcloud iam workforce-pools`

Create and manage workforce pools. Back to [index](index.md).

### `create`  ⚠️ write

Create a new workforce pool under an organization.

```bash
gcloud iam workforce-pools create WORKFORCE_POOL --organization
```

- `--organization`: The parent organization of the workforce pool to create.
- `--location`: The location for the workforce pool. To set the `location` attribute: *…

Flags: `--allowed-services`, `--async`, `--description`, `--disable-programmatic-signin`, `--disabled`, `--display-name`, `--session-duration`

### `create-cred-config`  ⚠️ write

Create a configuration file for generated credentials.

```bash
gcloud iam workforce-pools create-cred-config AUDIENCE (--credential-source-file \| --credential-source-url \| --executable-command) --output-file --workforce-pool-user-project
gcloud iam workforce-pools create-cred-config $WORKFORCE_POOL_ID/$PROVIDER_ID --credential-source-file=$PATH_TO_OIDC_ID_TOKEN --workforce-pool-user-project=$PROJECT_NUMBER --output-file=credentials.json
gcloud iam workforce-pools create-cred-config locations/$REGION/workforcePools/$WORKFORCE_POOL_ID/providers/$PROVIDER_ID --credential-source-file=$PATH_TO_OIDC_ID_TOKEN --workforce-pool-user-project=$PROJECT_NUMBER --output-file=credentials.json
```

- `--credential-source-url`: The URL to obtain the credential from.
- `--executable-command`: The full command to run to retrieve the credential. Must be an absolute path…
- `--credential-source-file`: The location of the file which stores the credential.
- `--workforce-pool-user-project`: The client project number used to identify the application (client project) to…
- `--output-file`: Location to store the generated credential configuration file.

Flags: `--credential-source-field-name`, `--credential-source-headers`, `--credential-source-type`, `--executable-interactive-timeout-millis`, `--executable-output-file`, `--executable-timeout-millis`, `--service-account`, `--service-account-token-lifetime-seconds`, `--subject-token-type`

### `create-login-config`  ⚠️ write

Create a login configuration file to enable sign-in via a web-based authorization flow using Workforce Identity Federation.

```bash
gcloud iam workforce-pools create-login-config AUDIENCE --output-file
gcloud iam workforce-pools create-login-config $WORKFORCE_POOL_ID/$PROVIDER_ID --output-file=login-config.json
gcloud iam workforce-pools create-login-config locations/global/workforcePools/$WORKFORCE_POOL_ID/providers/$PROVIDER_ID --output-file=login-config.json
```

- `--output-file`: Location to store the generated login configuration file.

Flags: `--activate`

### `delete`  ⚠️ write

Delete a workforce pool.

```bash
gcloud iam workforce-pools delete WORKFORCE_POOL
gcloud iam workforce-pools delete my-workforce-pool --location=global
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Describe a workforce pool.

```bash
gcloud iam workforce-pools describe WORKFORCE_POOL
gcloud iam workforce-pools describe my-workforce-pool --location=global
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…

### `get-iam-policy`

Get the IAM policy for a workforce pool.

```bash
gcloud iam workforce-pools get-iam-policy WORKFORCE_POOL
gcloud iam workforce-pools get-iam-policy my-workforce-pool --location=global
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List the workforce pools for an organization.

```bash
gcloud iam workforce-pools list --location --organization
```

- `--location`: The location of the workforce pools to list.
- `--organization`: The parent organization of the workforce pools to list.

Flags: `--filter`, `--limit`, `--page-size`, `--show-deleted`, `--sort-by`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a workforce pool.

```bash
gcloud iam workforce-pools set-iam-policy WORKFORCE_POOL POLICY_FILE
gcloud iam workforce-pools set-iam-policy my-workforce-pool policy.json --location=global
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…

### `undelete`  ⚠️ write

Undelete a workforce pool.

```bash
gcloud iam workforce-pools undelete WORKFORCE_POOL
gcloud iam workforce-pools undelete my-workforce-pool --location=global
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…

Flags: `--async`

### `update`  ⚠️ write

Update a workforce pool.

```bash
gcloud iam workforce-pools update WORKFORCE_POOL
gcloud iam workforce-pools update my-workforce-pool --location=global --display-name="My Workforce Pool" --description="My workforce pool description." --session-duration="7200s" --disabled
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--display-name`: A display name for the workforce pool. Cannot exceed 32 characters in length.
- `--description`: A description for the workforce pool. Cannot exceed 256 characters in length.
- `--session-duration`: How long the Google Cloud access tokens, console sign-in sessions, and gcloud…
- `--disabled`: Disables the workforce pool. You cannot use a disabled workforce pool to…

Flags: `--async`, `--disable-programmatic-signin`
