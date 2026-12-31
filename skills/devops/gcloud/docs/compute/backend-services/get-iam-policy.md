# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `get-iam-policy`

Get the IAM policy for a Compute Engine backend service.

```bash
gcloud compute backend-services get-iam-policy BACKEND_SERVICE_NAME
gcloud compute backend-services get-iam-policy my-backend-service --region=REGION
gcloud compute backend-services get-iam-policy my-backend-service --global
```

- `--region`: Region of the backend service to operate on. Overrides the default…
- `--global`: If set, the backend service is global.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
