# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `delete-signed-url-key`  ⚠️ write

Delete Cloud CDN Signed URL key from a backend service.

```bash
gcloud compute backend-services delete-signed-url-key BACKEND_SERVICE_NAME --key-name
```

- `--key-name`: Name of the Cloud CDN Signed URL key.
