# `gcloud iap oauth-clients`

*(DEPRECATED)* Manage IAP OAuth clients. Back to [index](index.md).

### `create`  ⚠️ write

*(DEPRECATED)* Create a Cloud IAP OAuth client in the project.

```bash
gcloud iap oauth-clients create BRAND --display-name
gcloud iap oauth-clients create BRAND --display_name=DISPLAY_NAME
gcloud iap oauth-clients create BRAND --display_name=DISPLAY_NAME --project=PROJECT_ID
```

- `--display-name`: User friendly name for the Cloud IAP OAuth client.

### `delete`  ⚠️ write

*(DEPRECATED)* Delete a Cloud IAP OAuth client.

```bash
gcloud iap oauth-clients delete NAME
gcloud iap oauth-clients delete CLIENT --brand=BRAND
gcloud iap oauth-clients delete CLIENT --brand=BRAND --project=PROJECT_ID
```

- `--brand`: The name of the OAuth brand. To set the `brand` attribute: * provide the…

### `describe`

*(DEPRECATED)* Describe a Cloud IAP OAuth client.

```bash
gcloud iap oauth-clients describe NAME
gcloud iap oauth-clients describe NAME
gcloud iap oauth-clients describe NAME --brand=BRAND
```

- `--brand`: The name of the OAuth brand. To set the `brand` attribute: * provide the…

### `list`

*(DEPRECATED)* List Cloud IAP OAuth clients in the Cloud OAuth brand.

```bash
gcloud iap oauth-clients list NAME
gcloud iap oauth-clients list BRAND
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `reset-secret`  ⚠️ write

*(DEPRECATED)* Reset a Cloud IAP OAuth client secret.

```bash
gcloud iap oauth-clients reset-secret NAME
gcloud iap oauth-clients reset-secret NAME
gcloud iap oauth-clients reset-secret NAME --brand=BRAND
```

- `--brand`: The name of the OAuth brand. To set the `brand` attribute: * provide the…
