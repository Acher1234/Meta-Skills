# `gcloud vmware private-clouds dns-forwarding`

Manage dns-forwarding in Google Cloud VMware Engine. Back to [index](index.md).

### `describe`

Describe a Google Cloud VMware Engine dns-forwarding.

```bash
gcloud vmware private-clouds dns-forwarding describe --private-cloud
gcloud vmware private-clouds dns-forwarding describe --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds dns-forwarding describe --private-cloud=my-private-cloud
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

### `update`  ⚠️ write

Update a Google Cloud VMware Engine dns-forwarding.

```bash
gcloud vmware private-clouds dns-forwarding update --private-cloud
gcloud vmware private-clouds dns-forwarding update --location=us-west2-a --project=my-project --private-cloud=my-private-cloud  --rule=domain=activedirectory.my.corp,name-servers=192.168.20.15;192.168.20.16 --rule=domain=proxy.my.corp,name-servers=192.168.30.15;192.168.30.16
gcloud vmware private-clouds dns-forwarding update --private-cloud=my-private-cloud --rule=domain=activedirectory.my.corp,name-servers=192.168.20.15;192.168.20.16 --rule=domain=proxy.my.corp,name-servers=192.168.30.15;192.168.30.16
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--rule`: Domain name and the name servers used to resolve DNS requests for this domain.

Flags: `--async`
