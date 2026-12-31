# `gcloud developer-connect connections`

Manage connection resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a connection resource.

```bash
gcloud developer-connect connections create CONNECTION
gcloud developer-connect connections create my-connection --github-config-app=developer-connect --github-config-authorizer-credential-oauth-token-secret-version=projects/my-project/secrets/my-oauth-token/versions/1 --github-config-app-installation-id=12345 --location=us-central1
gcloud developer-connect connections create my-connection --github-enterprise-config-host-uri=https://ghe.mycompany.com --github-enterprise-config-app-id=12345 --location=us-central1
```

- `--location`: For resources [connection,…
- `--github-config-app`: The GitHub Application that was installed to the GitHub user or organization.…
- `--github-config-authorizer-credential-oauth-token-secret-version`: ID of the secretVersion or fully qualified identifier for the secretVersion.…
- `--github-config-app-installation-id`: GitHub App installation id.
- `--github-enterprise-config-host-uri`: The URI of the GitHub Enterprise host this connection is for.

Flags: `--annotations`, `--async`, `--bitbucket-cloud-config-authorizer-credential-user-token-secret-version`, `--bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version`, `--bitbucket-cloud-config-webhook-secret-version`, `--bitbucket-cloud-config-workspace`, `--bitbucket-data-center-config-authorizer-credential-user-token-secret-version`, `--bitbucket-data-center-config-host-uri`, `--bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version`, `--bitbucket-data-center-config-service-directory`, `--bitbucket-data-center-config-ssl-ca-certificate`, `--bitbucket-data-center-config-webhook-secret-version`, `--crypto-key-config-reference`, `--disabled`, `--etag`, `--git-proxy-config-enabled`, `--github-enterprise-config-app-id`, `--github-enterprise-config-app-installation-id`, `--github-enterprise-config-organization`, `--github-enterprise-config-private-key-secret-version` (+25 more: `--help`)

### `delete`  ⚠️ write

Delete a single connection.

```bash
gcloud developer-connect connections delete CONNECTION
gcloud developer-connect connections delete my-connection --location=us-central1
```

- `--location`: The location id of the connection resource. To set the `location` attribute: *…

Flags: `--async`, `--etag`, `--request-id`, `--validate-only`

### `describe`

Get details of a single connection resource.

```bash
gcloud developer-connect connections describe CONNECTION
gcloud developer-connect connections describe my-connection --location=us-central1
```

- `--location`: The location id of the connection resource. To set the `location` attribute: *…

### `list`

List connections.

```bash
gcloud developer-connect connections list --location
gcloud developer-connect connections list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the parameters of a single connection.

```bash
gcloud developer-connect connections update CONNECTION
gcloud developer-connect connections update my-connection --labels=key1=value1 --location=us-central1
```

- `--location`: For resources [connection,…
- `--labels`: Set labels to new value. Labels as key value pairs. *KEY*::: Keys must start…

Flags: `--allow-missing`, `--annotations`, `--async`, `--bitbucket-cloud-config-authorizer-credential-user-token-secret-version`, `--bitbucket-cloud-config-read-authorizer-credential-user-token-secret-version`, `--bitbucket-cloud-config-workspace`, `--bitbucket-data-center-config-authorizer-credential-user-token-secret-version`, `--bitbucket-data-center-config-host-uri`, `--bitbucket-data-center-config-read-authorizer-credential-user-token-secret-version`, `--bitbucket-data-center-config-service-directory`, `--bitbucket-data-center-config-ssl-ca-certificate`, `--crypto-key-config-reference`, `--disabled`, `--etag`, `--git-proxy-config-enabled`, `--github-config-app-installation-id`, `--github-config-authorizer-credential-oauth-token-secret-version`, `--github-enterprise-config-app-id`, `--github-enterprise-config-app-installation-id`, `--github-enterprise-config-host-uri` (+40 more: `--help`)
