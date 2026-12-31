# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `add-signed-url-key`  ⚠️ write

Add Cloud CDN Signed URL key to a backend service.

```bash
gcloud compute backend-services add-signed-url-key BACKEND_SERVICE_NAME --key-file --key-name
```

- `--key-file`: The file containing the RFC 4648 Section 5 base64url encoded 128-bit secret…
- `--key-name`: Name of the Cloud CDN Signed URL key.
