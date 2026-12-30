# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `add-service-bindings`  ⚠️ write

Add service bindings to a backend service.

```bash
gcloud compute backend-services add-service-bindings BACKEND_SERVICE_NAME --service-bindings
gcloud compute backend-services add-service-bindings NAME             --service-bindings=SERVICE_BINDING1 --global
```

- `--service-bindings`: List of service binding names to be added to the backend service.
- `--region`: Region of the backend service to operate on. Overrides the default…
- `--global`: If set, the backend service is global.
