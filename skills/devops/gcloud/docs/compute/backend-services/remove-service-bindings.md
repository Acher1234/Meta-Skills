# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `remove-service-bindings`  ⚠️ write

Remove service bindings from a backend service.

```bash
gcloud compute backend-services remove-service-bindings BACKEND_SERVICE_NAME --service-bindings
gcloud compute backend-services remove-service-bindings NAME           --service-bindings=SERVICE_BINDING1 --global
```

- `--service-bindings`: List of service binding names to be removed from the backend service.
- `--region`: Region of the backend service to operate on. Overrides the default…
- `--global`: If set, the backend service is global.
