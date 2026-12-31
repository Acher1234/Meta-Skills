# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `set-service-account`  ⚠️ write

Set a service account and access scopes for a Compute Engine VM instance.

```bash
gcloud compute instances set-service-account INSTANCE_NAME
gcloud compute instances set-service-account example-instance --scopes=cloud-platform --zone=us-central1-b --service-account=example-account
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--scopes`: If not provided, the instance will keep the scopes it currently has. SCOPE can…
- `--service-account`: A service account is an identity attached to the instance. Its access tokens…

Flags:  (+2 more: `--help`)
