# `gcloud vmware private-clouds hcx activationkeys`

Manage VMware HCX activation keys using Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Cloud VMware HCX activation key.

```bash
gcloud vmware private-clouds hcx activationkeys create HCX_ACTIVATION_KEY
gcloud vmware private-clouds hcx activationkeys create key1 --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds hcx activationkeys create my-cluster --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`

### `describe`

Describe a Google Cloud VMware HCX activation key.

```bash
gcloud vmware private-clouds hcx activationkeys describe HCX_ACTIVATION_KEY
gcloud vmware private-clouds hcx activationkeys describe key1 --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds hcx activationkeys describe key1 --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

### `list`

List HCX activation keys in a Google Cloud VMware Engine private cloud.

```bash
gcloud vmware private-clouds hcx activationkeys list --private-cloud
gcloud vmware private-clouds hcx activationkeys list --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds hcx activationkeys list --private-cloud=my-private-cloud
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
