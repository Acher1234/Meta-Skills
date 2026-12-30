# `gcloud compute instance-groups managed`

Read and manipulate Compute Engine managed instance groups. Back to [instance-groups.managed](../instance-groups.managed.md).

### `set-named-ports`  ⚠️ write

Sets the list of named ports for an instance group.

```bash
gcloud compute instance-groups managed set-named-ports NAME --named-ports
gcloud compute instance-groups managed set-named-ports example-instance-group --named-ports=example-service:1111 --zone=us-central1-a
gcloud compute instance-groups managed set-named-ports example-instance-group --named-ports="" --zone=us-central1-a
```

- `--named-ports`: The comma-separated list of key:value pairs representing the service name and…
- `--region`: Region of the instance group to operate on. If not specified, you might be…
- `--zone`: Zone of the instance group to operate on. If not specified, you might be…
