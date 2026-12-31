# `gcloud network-services multicast-domain-activations`

Manage Network Services MulticastDomainActivations. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicast domain activation.

```bash
gcloud network-services multicast-domain-activations create MULTICAST_DOMAIN_ACTIVATION --multicast-domain
gcloud network-services multicast-domain-activations create my-multicast-domain-activation --multicast-domain=path-to-md --location=zone
```

- `--multicast-domain`: The multicast domain to be used.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--aggr-egress-pps`, `--aggr-ingress-pps`, `--async`, `--avg-packet-size`, `--description`, `--disable-placement-policy`, `--labels`, `--max-per-group-ingress-pps`, `--max-per-group-subscribers`

### `delete`  ⚠️ write

Delete a multicast domain activation.

```bash
gcloud network-services multicast-domain-activations delete MULTICAST_DOMAIN_ACTIVATION
gcloud network-services multicast-domain-activations delete my-multicast-domain-activation --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a multicast domain activation.

```bash
gcloud network-services multicast-domain-activations describe MULTICAST_DOMAIN_ACTIVATION
gcloud network-services multicast-domain-activations describe my-multicast-domain-activation --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List multicast domain activations.

```bash
gcloud network-services multicast-domain-activations list --location
gcloud network-services multicast-domain-activations list --location=zone
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicast domain activation.

```bash
gcloud network-services multicast-domain-activations update MULTICAST_DOMAIN_ACTIVATION
gcloud network-services multicast-domain-activations update my-multicast-domain-activation --aggr-egress-pps=10000 --max-per-group-subscribers=10 --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--aggr-egress-pps`: Aggregated egress packets per second for all multicast groups in the domain in…
- `--max-per-group-subscribers`: Maximum number of subscribers for a single multicast group in this zone.

Flags: `--aggr-ingress-pps`, `--async`, `--avg-packet-size`, `--description`, `--max-per-group-ingress-pps` (+3 more: `--help`)
