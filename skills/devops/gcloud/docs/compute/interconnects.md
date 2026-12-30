# `gcloud compute interconnects`

Read and manipulate Compute Engine interconnects. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine interconnect.

```bash
gcloud compute interconnects create NAME --interconnect-type --link-type --location --requested-link-count
gcloud compute interconnects create example-interconnect --customer-name="Example Customer Name" --interconnect-type=DEDICATED --link-type=LINK_TYPE_ETHERNET_10G_LR --location=example-zone1-1 --requested-link-count=1 --noc-contact-email=noc@example.com --description="Example interconnect"
gcloud compute interconnects create example-cc-interconnect --interconnect-type=DEDICATED --link-type=LINK_TYPE_ETHERNET_10G_LR --location=example-zone1-1 --requested-link-count=1 --remote-location=example-remote-location --noc-contact-email=noc@example.com --description="Example Cross-Cloud Interconnect"
```

- `--location`: The location for the interconnect. The locations can be listed by using the…
- `--interconnect-type`: Type of the interconnect. _INTERCONNECT_TYPE_ must be one of: *DEDICATED*:::…
- `--link-type`: Type of the link for the interconnect. _LINK_TYPE_ must be one of:…
- `--requested-link-count`: Target number of physical links in the link bundle.
- `--customer-name`: Customer name to put in the Letter of Authorization as the party authorized to…

Flags: `--admin-enabled`, `--description`, `--noc-contact-email`, `--remote-location`, `--requested-features`, `--resource-manager-tags`, `--subzone`

### `delete`  ⚠️ write

Delete Compute Engine interconnects.

```bash
gcloud compute interconnects delete NAME …
```

### `describe`

Describe a Compute Engine interconnect.

```bash
gcloud compute interconnects describe NAME
```

### `get-diagnostics`

Get diagnostics of a Compute Engine interconnect.

```bash
gcloud compute interconnects get-diagnostics NAME
```

### `list`

List Google Compute Engine interconnects.

```bash
gcloud compute interconnects list
gcloud compute interconnects list
gcloud compute interconnects list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `set-name`  ⚠️ write

Set the name of a Compute Engine interconnect.

```bash
gcloud compute interconnects set-name NAME --new-name
gcloud compute interconnects set-name interconnect-1 --new-name=interconnect-2
```

- `--new-name`: Specifies the new name of the interconnect.

### `update`  ⚠️ write

Update a Compute Engine interconnect.

```bash
gcloud compute interconnects update NAME
```

- `--location`: The location for the interconnect. The locations can be listed by using the…

Flags: `--admin-enabled`, `--description`, `--noc-contact-email`, `--requested-link-count`
