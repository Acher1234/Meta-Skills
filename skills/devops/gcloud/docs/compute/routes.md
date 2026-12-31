# `gcloud compute routes`

Read and manipulate routes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new route.

```bash
gcloud compute routes create NAME --destination-range (--next-hop-address \| --next-hop-gateway \| --next-hop-ilb \| --next-hop-instance \| …)
```

- `--destination-range`: The destination range of outgoing packets that the route will apply to. To…
- `--next-hop-address`: Specifies the IP address of an instance that should handle matching packets.…
- `--next-hop-gateway`: Specifies the gateway that should handle matching packets. Currently, the only…
- `--next-hop-ilb`: Specifies the name or IP address of a forwarding rule for an internal TCP/UDP…
- `--next-hop-instance`: Specifies the name of an instance that should handle traffic matching this…

Flags: `--description`, `--network`, `--next-hop-ilb-region`, `--next-hop-instance-zone`, `--next-hop-vpn-tunnel`, `--next-hop-vpn-tunnel-region`, `--priority`, `--resource-manager-tags`, `--tags`

### `delete`  ⚠️ write

Delete routes.

```bash
gcloud compute routes delete NAME …
```

### `describe`

Describe a route.

```bash
gcloud compute routes describe NAME
```

### `list`

List non-dynamic Google Compute Engine routes.

```bash
gcloud compute routes list [NAME …]
gcloud compute routes list
gcloud compute routes list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`
