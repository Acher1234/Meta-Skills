# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `import`  ⚠️ write

Import a backend service.

```bash
gcloud compute backend-services import BACKEND_SERVICE_NAME
gcloud compute backend-services import NAME --source=<path-to-file> --global
```

- `--region`: Region of the backend service to import. Overrides the default…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…
- `--global`: If set, the backend service is global.
