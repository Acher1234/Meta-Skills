# `gcloud edge-cloud networking routers`

Manage Distributed Cloud Edge Network routers. Back to [index](index.md).

### `add-bgp-peer`  ⚠️ write

Add a BGP peer to a Distributed Cloud Edge Network router.

```bash
gcloud edge-cloud networking routers add-bgp-peer ROUTER --interface --peer-asn (--peer-ipv4-range) --peer-name
gcloud edge-cloud networking routers add-bgp-peer my-router --interface=my-int-r1 --peer-asn=33333 --peer-name=peer1 --peer-ipv4-range=208.117.254.232/31 --location=us-central1 --zone=us-central1-edge-den1
```

- `--interface`: The name of the interface for this BGP peer.
- `--peer-asn`: The BGP autonomous system number (ASN) for this BGP peer. Must be a 16-bit or…
- `--peer-name`: The name of the new BGP peer being added.
- `--peer-ipv4-range`: The IPv4 link-local address range of the peer router.
- `--location`: The Cloud location for the router. To set the `location` attribute: * provide…

Flags: `--async`, `--zone`

### `add-interface`  ⚠️ write

Add an interface to a Distributed Cloud Edge Network router.

```bash
gcloud edge-cloud networking routers add-interface ROUTER --interface-name
gcloud edge-cloud networking routers add-interface my-router --interface-name=my-int-r1 --interconnect-attachment=my-link-attachment --ip-address=208.117.254.233 --ip-mask-length=31 --location=us-central1 --zone=us-central1-edge-den1
gcloud edge-cloud networking routers add-interface my-router --interface-name=my-int-r2 --subnetwork=my-subnet --location=us-central1 --zone=us-central1-edge-den1
```

- `--interface-name`: The name of the interface being added.
- `--location`: The Cloud location for the router. To set the `location` attribute: * provide…
- `--zone`: The zone of the router. To set the `zone` attribute: * provide the argument…
- `--interconnect-attachment`: Interconnect attachment of the interface being added.
- `--ip-address`: Link-local address of the router for this interface.

Flags: `--async`, `--ip-mask-length`, `--loopback-ip-addresses`, `--subnetwork`

### `create`  ⚠️ write

Create a Distributed Cloud Edge Network router.

```bash
gcloud edge-cloud networking routers create ROUTER --asn --network
gcloud edge-cloud networking routers create my-router --network=my-network --location=us-central1 --zone=us-central1-edge-den1 --asn=65555
```

- `--network`: The network that this subnetwork belongs to.
- `--asn`: The locally assigned BGP ASN.
- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Distributed Cloud Edge Network router.

```bash
gcloud edge-cloud networking routers delete ROUTER
gcloud edge-cloud networking routers delete my-router --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

Flags: `--async`

### `describe`

Show details about the Distributed Cloud Edge Network router.

```bash
gcloud edge-cloud networking routers describe ROUTER
gcloud edge-cloud networking routers describe my-router --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

### `get-status`

Get the status of a specified Distributed Cloud Edge Network router.

```bash
gcloud edge-cloud networking routers get-status ROUTER
gcloud edge-cloud networking routers get-status my-router --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The Cloud location for the router. To set the `location` attribute: * provide…
- `--zone`: The zone of the router. To set the `zone` attribute: * provide the argument…

### `list`

List Distributed Cloud Edge Network routers.

```bash
gcloud edge-cloud networking routers list --zone
gcloud edge-cloud networking routers list --location=us-central1 --zone=us-central1-edge-den1
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--location`: The global location name. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-bgp-peer`  ⚠️ write

Remove a BGP peer from a Distributed Cloud Edge Network router.

```bash
gcloud edge-cloud networking routers remove-bgp-peer ROUTER (--peer-name \| --peer-names)
gcloud edge-cloud networking routers remove-bgp-peer my-router --peer-name=peer1 --location=us-central1 --zone=us-central1-edge-den1
```

- `--peer-names`: The list of names for peers being removed. Only single value allowed currently.
- `--peer-name`: The name of the BGP peer being removed.
- `--location`: The Cloud location for the router. To set the `location` attribute: * provide…
- `--zone`: The zone of the router. To set the `zone` attribute: * provide the argument…

Flags: `--async`

### `remove-interface`  ⚠️ write

remove an interface on a Distributed Cloud Edge Network router.

```bash
gcloud edge-cloud networking routers remove-interface ROUTER (--interface-name \| --interface-names)
gcloud edge-cloud networking routers remove-interface my-router --interface-name=my-int-r1 --location=us-central1 --zone=us-central1-edge-den1
```

- `--interface-names`: The list of names for interfaces being removed.
- `--interface-name`: The name of the interface being removed.
- `--location`: The Cloud location for the router. To set the `location` attribute: * provide…
- `--zone`: The zone of the router. To set the `zone` attribute: * provide the argument…

Flags: `--async`
