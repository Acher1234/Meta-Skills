# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `test-iam-permissions`

Test IAM permissions for a Compute Engine instance.

```bash
gcloud compute instances test-iam-permissions INSTANCE_NAME --permissions
gcloud compute instances test-iam-permissions instance-1 --permissions=compute.instances.get
```

- `--permissions`: Single IAM permission to test.
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
