# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `set-iam-policy`  ⚠️ write

Set IAM policy for a Compute Engine instance.

```bash
gcloud compute instances set-iam-policy INSTANCE POLICY_FILE
gcloud compute instances set-iam-policy my-instance --zone=ZONE policy.json
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
