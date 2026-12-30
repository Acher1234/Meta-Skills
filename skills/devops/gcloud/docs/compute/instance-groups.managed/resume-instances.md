# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `resume-instances`  ⚠️ write

Resume the suspended instances in a managed instance group.

```bash
gcloud compute instance-groups managed resume-instances NAME --instances
gcloud compute instance-groups managed resume-instances example-managed-instance-group --zone=us-central1-a --instances=example-instance
```

- `--instances`: Comma-separated list of instance names within the managed instance group to…
- `--region`: Region of the managed instance group to operate on. If not specified, you…
- `--zone`: Zone of the managed instance group to operate on. If not specified, you might…
