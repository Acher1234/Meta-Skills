# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `describe`

Display detailed information about a backend service.

```bash
gcloud compute backend-services describe BACKEND_SERVICE_NAME
gcloud compute backend-services describe --global
gcloud compute backend-services describe --region=us-central1
```

- `--region`: Region of the backend service to describe. Overrides the default…
- `--global`: If set, the backend service is global.
