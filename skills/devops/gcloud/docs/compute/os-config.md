# `gcloud compute os-config`

Manage OS Config tasks for Compute Engine VM instances. Back to [index](index.md).

### `troubleshoot`

Troubleshoot issues with the setup of VM Manager on a specified VM instance.

```bash
gcloud compute os-config troubleshoot INSTANCE_NAME
gcloud compute os-config troubleshoot my-instance --zone=us-west1-a
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
