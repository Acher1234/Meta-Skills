# `gcloud iap oauth-brands`

*(DEPRECATED)* Manage IAP OAuth brands. Back to [index](index.md).

### `create`  ⚠️ write

*(DEPRECATED)* Create a Cloud OAuth brand for the project.

```bash
gcloud iap oauth-brands create --application-title --support-email
gcloud iap oauth-brands create --application_title=APPLICATION_TITLE --support_email=SUPPORT_EMAIL
```

- `--application-title`: Application name displayed on the OAuth consent screen.
- `--support-email`: Support email displayed on the OAuth consent screen.

### `describe`

*(DEPRECATED)* Describe a Cloud OAuth brand.

```bash
gcloud iap oauth-brands describe NAME
gcloud iap oauth-brands describe NAME
gcloud iap oauth-brands describe NAME --project=PROJECT_ID
```

### `list`

*(DEPRECATED)* List Cloud OAuth brands in the project.

```bash
gcloud iap oauth-brands list
gcloud iap oauth-brands list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
