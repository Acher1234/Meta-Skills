# `gcloud developer-connect account-connectors`

Manage Account Connector resources. Back to [index](index.md).

### `create`  ⚠️ write

Create accountConnectors.

```bash
gcloud developer-connect account-connectors create ACCOUNT_CONNECTOR
gcloud developer-connect account-connectors create
```

- `--location`: For resources [account_connector, custom-oauth-config-service-directory],…

Flags: `--annotations`, `--async`, `--custom-oauth-config-auth-uri`, `--custom-oauth-config-client-id`, `--custom-oauth-config-client-secret`, `--custom-oauth-config-host-uri`, `--custom-oauth-config-pkce-disabled`, `--custom-oauth-config-scm-provider`, `--custom-oauth-config-scopes`, `--custom-oauth-config-service-directory`, `--custom-oauth-config-ssl-ca-certificate`, `--custom-oauth-config-token-uri`, `--etag`, `--labels`, `--namespace`, `--provider-oauth-config-scopes`, `--provider-oauth-config-system-id`, `--proxy-config-enabled`, `--request-id`, `--validate-only`

### `delete`  ⚠️ write

Delete accountConnectors.

```bash
gcloud developer-connect account-connectors delete ACCOUNT_CONNECTOR
gcloud developer-connect account-connectors delete
```

- `--location`: The location id of the accountConnector resource. To set the `location`…

Flags: `--async`, `--etag`, `--force`, `--request-id`, `--validate-only`

### `describe`

Describe accountConnectors.

```bash
gcloud developer-connect account-connectors describe ACCOUNT_CONNECTOR
gcloud developer-connect account-connectors describe
```

- `--location`: The location id of the accountConnector resource. To set the `location`…

### `list`

List accountConnectors.

```bash
gcloud developer-connect account-connectors list --location
gcloud developer-connect account-connectors list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update accountConnectors.

```bash
gcloud developer-connect account-connectors update ACCOUNT_CONNECTOR
gcloud developer-connect account-connectors update
```

- `--location`: For resources [account_connector, custom-oauth-config-service-directory],…

Flags: `--allow-missing`, `--annotations`, `--async`, `--custom-oauth-config-client-id`, `--custom-oauth-config-client-secret`, `--custom-oauth-config-host-uri`, `--custom-oauth-config-pkce-disabled`, `--custom-oauth-config-scm-provider`, `--custom-oauth-config-scopes`, `--custom-oauth-config-service-directory`, `--custom-oauth-config-ssl-ca-certificate`, `--etag`, `--labels`, `--namespace`, `--provider-oauth-config-scopes`, `--proxy-config-enabled`, `--request-id`, `--validate-only` (+9 more: `--help`)
