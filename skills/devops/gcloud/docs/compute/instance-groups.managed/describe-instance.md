# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `describe-instance`

Describe an instance in a managed instance group.

```bash
gcloud compute instance-groups managed describe-instance NAME --instance
gcloud compute instance-groups managed describe-instance my-group --instance=instance-1 --region=europe-west4
```

- `--instance`: Name of the managed instance to describe. The specified value must be a string…
- `--zone`: Zone of the managed instance group to describe an instance in. If not…
- `--region`: Region of the managed instance group to describe an instance in. If not…
