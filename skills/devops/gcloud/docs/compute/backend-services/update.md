# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `update`  ⚠️ write

Update a backend service.

```bash
gcloud compute backend-services update BACKEND_SERVICE_NAME
```

- `--region`: Region of the backend service to update. Overrides the default…

Flags: `--affinity-cookie-name`, `--affinity-cookie-path`, `--affinity-cookie-ttl`, `--bypass-cache-on-request-headers`, `--cache-key-include-host`, `--cache-key-include-http-header`, `--cache-key-include-named-cookie`, `--cache-key-include-protocol`, `--cache-key-include-query-string`, `--cache-key-query-string-blacklist`, `--cache-key-query-string-whitelist`, `--cache-mode`, `--circuit-breakers-max-connections`, `--circuit-breakers-max-pending-requests`, `--circuit-breakers-max-requests`, `--circuit-breakers-max-requests-per-connection`, `--circuit-breakers-max-retries`, `--client-ttl`, `--compression-mode`, `--connection-drain-on-failover` (+96 more: `--help`)
