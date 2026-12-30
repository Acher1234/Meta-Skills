# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `export`

Export a backend service.

```bash
gcloud compute backend-services export BACKEND_SERVICE_NAME
gcloud compute backend-services export NAME --destination=<path-to-file> --global
```

- `--region`: Region of the backend service to export. Overrides the default…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…
- `--global`: If set, the backend service is global.
