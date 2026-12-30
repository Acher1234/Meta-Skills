# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `add-backend`  ⚠️ write

Add a backend to a backend service.

```bash
gcloud compute backend-services add-backend BACKEND_SERVICE_NAME
```

- `--region`: Region of the backend service to operate on. Overrides the default…

Flags: `--balancing-mode`, `--capacity-scaler`, `--custom-metrics`, `--custom-metrics-file`, `--description`, `--failover`, `--global`, `--global-network-endpoint-group`, `--instance-group`, `--instance-group-region`, `--instance-group-zone`, `--max-connections`, `--max-connections-per-endpoint`, `--max-connections-per-instance`, `--max-in-flight-requests`, `--max-in-flight-requests-per-endpoint`, `--max-in-flight-requests-per-instance`, `--max-rate`, `--max-rate-per-endpoint`, `--max-rate-per-instance` (+6 more: `--help`)
