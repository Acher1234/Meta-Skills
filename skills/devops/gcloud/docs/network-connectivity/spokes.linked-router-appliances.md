# `gcloud network-connectivity spokes linked-router-appliances`

Manage Router appliance spokes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Router appliance spoke.

```bash
gcloud network-connectivity spokes linked-router-appliances create SPOKE --hub --router-appliance
gcloud network-connectivity spokes linked-router-appliances create my-spoke --hub="https://www.googleapis.com/networkconnectivity/v1/projects/my-project/locations/global/hubs/my-hub" --region=us-central1 --router-appliance=instance=https://www.googleapis.com/compute/v1/projects/my-project/zones/us-central1-a/instances/vm1,ip=10.10.0.1 --router-appliance=instance=https://www.googleapis.com/compute/v1/projects/my-project/zones/us-central1-a/instances/vm2,ip=10.10.0.2 --site-to-site-data-transfer
```

- `--hub`: Hub that the spoke will attach to. The hub must already exist.
- `--router-appliance`: Router appliance instance(s) that the spoke provides connectivity to. The…
- `--region`: The location Id. To set the `region` attribute: * provide the argument `spoke`…
- `--site-to-site-data-transfer`: Whether to enable site-to-site data transfer for this spoke. Data transfer is…

Flags: `--async`, `--description`, `--exclude-export-ranges`, `--exclude-import-ranges`, `--group`, `--include-export-ranges`, `--include-import-ranges`, `--labels`

### `update`  ⚠️ write

Update a Router appliance spoke.

```bash
gcloud network-connectivity spokes linked-router-appliances update SPOKE
gcloud network-connectivity spokes linked-router-appliances update my-spoke --region=us-central1 --description="new spoke description"
gcloud network-connectivity spokes linked-router-appliances update my-spoke --region=us-central1 --router-appliance=instance=https://www.googleapis.com/compute/v1/projects/my-project/zones/us-central1-a/instances/vm1,ip=10.10.0.1 --router-appliance=instance=https://www.googleapis.com/compute/v1/projects/my-project/zones/us-central1-a/instances/vm2,ip=10.10.0.2
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument `spoke`…
- `--description`: New description of the spoke.
- `--router-appliance`: Router appliance instance(s) with which to replace the set of instances…

Flags: `--async`, `--exclude-export-ranges`, `--exclude-import-ranges`, `--include-export-ranges`, `--include-import-ranges` (+3 more: `--help`)
