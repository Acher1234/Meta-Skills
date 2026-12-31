# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `import`  ⚠️ write

Create Compute Engine virtual machine instances from virtual appliance in OVA/OVF format.

```bash
gcloud compute instances import INSTANCE_NAME --source-uri
gcloud compute instances import my-instance --source-uri=gs://my-bucket/my-dir
```

- `--source-uri`: Cloud Storage path to one of: OVF descriptor OVA file Directory with OVF…
- `--zone`: Zone of the instance to import. If not specified and the `compute/zone`…

Flags: `--async`, `--byol`, `--can-ip-forward`, `--cloudbuild-service-account`, `--compute-service-account`, `--custom-cpu`, `--custom-extensions`, `--custom-memory`, `--custom-vm-type`, `--deletion-protection`, `--description`, `--guest-environment`, `--guest-os-features`, `--hostname`, `--labels`, `--log-location`, `--machine-type`, `--network`, `--network-tier`, `--node` (+13 more: `--help`)
