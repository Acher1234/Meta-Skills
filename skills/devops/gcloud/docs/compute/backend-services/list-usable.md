# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `list-usable`

List usable backend services.

```bash
gcloud compute backend-services list-usable [BACKEND_SERVICE_NAME]
gcloud compute backend-services list-usable --global
gcloud compute backend-services list-usable --region=REGION
```

- `--region`: Region of the backend service to operate on. Overrides the default…
- `--global`: If set, the backend service is global.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
