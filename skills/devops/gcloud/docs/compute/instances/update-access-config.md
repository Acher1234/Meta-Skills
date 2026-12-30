# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `update-access-config`  ⚠️ write

Update a Compute Engine virtual machine access configuration.

```bash
gcloud compute instances update-access-config INSTANCE_NAME
gcloud compute instances update-access-config example-instance --network-interface=nic0 --zone=us-central1-b           --public-ptr --public-ptr-domain=exampledomain.com.
gcloud compute instances update-access-config example-instance --zone=us-central1-b           --ipv6-public-ptr-domain=exampledomain.com.
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--network-interface`: Specifies the name of the network interface which contains the access…
- `--public-ptr`: Creates a DNS PTR record for the external IP in the access configuration. This…
- `--public-ptr-domain`: Fully qualified domain name (FQDN) assigned as the custom DNS PTR record for…
- `--ipv6-public-ptr-domain`: Assigns a custom PTR domain for the external IPv6 in the access configuration.…

Flags:  (+3 more: `--help`)
