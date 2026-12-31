# `gcloud vmware private-clouds vcenter credentials`

Manage VMware vCenter credentials using Google Cloud VMware Engine. Back to [index](index.md).

### `describe`

Describe Google Cloud VMware Engine vCenter credentials.

```bash
gcloud vmware private-clouds vcenter credentials describe --private-cloud
gcloud vmware private-clouds vcenter credentials describe --private-cloud=my-private-cloud --location=us-west2-a --project=my-project
gcloud vmware private-clouds vcenter credentials describe --private-cloud=my-private-cloud
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

### `reset`  ⚠️ write

Reset VMware vCenter sign-in credentials associated with a Google Cloud VMware Engine private cloud.

```bash
gcloud vmware private-clouds vcenter credentials reset --private-cloud
gcloud vmware private-clouds vcenter credentials reset --private-cloud=my-private-cloud --location=us-west2-a --project=my-project
gcloud vmware private-clouds vcenter credentials reset --private-cloud=my-private-cloud
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--async`
