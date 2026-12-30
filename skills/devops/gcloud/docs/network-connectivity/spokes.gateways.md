# `gcloud network-connectivity spokes gateways`

Manage Gateway spokes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Gateway spoke.

```bash
gcloud network-connectivity spokes gateways create SPOKE --capacity --group --hub --ip-range-reservations --region
gcloud network-connectivity spokes gateways create myspoke --hub=my-hub --region us-central1 --group gateways --capacity 10g --ip-range-reservations 10.1.0.0/23
```

- `--region`: A Google Cloud region. To see the names of regions, see [Viewing a list of…
- `--hub`: Hub that the spoke will attach to. The hub must already exist.
- `--group`: Group that the spoke will be part of. The group must already exist.
- `--capacity`: Set the capacity of the gateway in Gbps. _CAPACITY_ must be one of: *10g*:::…
- `--ip-range-reservations`: The IP range reservation for the spoke.

Flags: `--async`, `--description`, `--labels`

### `update`  ⚠️ write

Update a Gateway spoke.

```bash
gcloud network-connectivity spokes gateways update SPOKE
gcloud network-connectivity spokes gateways update my-spoke --region=us-central1 --description="new spoke description"
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument `spoke`…
- `--description`: New description of the spoke.

Flags: `--async`, `--capacity` (+3 more: `--help`)
