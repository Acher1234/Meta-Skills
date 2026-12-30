# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `update-backend`  ⚠️ write

Update an existing backend of a load balancer or Traffic Director.

```bash
gcloud compute backend-services update-backend BACKEND_SERVICE_NAME
```

- `--region`: Region of the backend service to operate on. Overrides the default…

Flags: `--balancing-mode`, `--capacity-scaler`, `--custom-metrics`, `--custom-metrics-file`, `--description`, `--failover`, `--global`, `--instance-group`, `--instance-group-region`, `--instance-group-zone`, `--max-connections`, `--max-connections-per-endpoint`, `--max-connections-per-instance`, `--max-in-flight-requests`, `--max-in-flight-requests-per-endpoint`, `--max-in-flight-requests-per-instance`, `--max-rate`, `--max-rate-per-endpoint`, `--max-rate-per-instance`, `--max-utilization` (+5 more: `--help`)
