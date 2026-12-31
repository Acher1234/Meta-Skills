# `gcloud compute backend-services`

List, create, and delete backend services. Back to [backend-services](../backend-services.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Compute Engine backend service.

```bash
gcloud compute backend-services add-iam-policy-binding BACKEND_SERVICE_NAME --member --role
gcloud compute backend-services add-iam-policy-binding my-backend-service --region=REGION         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser' $ gcloud compute backend-services add-iam-policy-binding my-backend-service --global         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Region of the backend service to operate on. Overrides the default…
- `--global`: If set, the backend service is global.
