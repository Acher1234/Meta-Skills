# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `set-iam-policy`  ⚠️ write

Set the IAM policy binding for a Compute Engine backend service.

```bash
gcloud compute backend-services set-iam-policy BACKEND_SERVICE_NAME POLICY_FILE
gcloud compute backend-services set-iam-policy my-backend-service policy.json --region=REGION
gcloud compute backend-services set-iam-policy my-backend-service policy.json --global
```

- `--region`: Region of the backend service to operate on. Overrides the default…
- `--global`: If set, the backend service is global.
