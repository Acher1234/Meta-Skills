# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `test-iam-permissions`

Test IAM permissions for a Compute Engine backend service.

```bash
gcloud compute backend-services test-iam-permissions BACKEND_SERVICE_NAME --permissions
gcloud compute backend-services test-iam-permissions my-backend-service --global --permissions=compute.backendServices.get
gcloud compute backend-services test-iam-permissions my-backend-service --region=us-central1 --permissions=compute.regionBackendServices.get
```

- `--permissions`: The set of permissions to check for the resource.
- `--region`: Region of the backend service to operate on. Overrides the default…
- `--global`: If set, the backend service is global.
