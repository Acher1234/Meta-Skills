# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Compute Engine backend service.

```bash
gcloud compute backend-services remove-iam-policy-binding BACKEND_SERVICE_NAME --member --role
gcloud compute backend-services remove-iam-policy-binding my-backend-service --region=REGION         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser' $ gcloud compute backend-services remove-iam-policy-binding my-backend-service --global         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Region of the backend service to operate on. Overrides the default…
- `--global`: If set, the backend service is global.
