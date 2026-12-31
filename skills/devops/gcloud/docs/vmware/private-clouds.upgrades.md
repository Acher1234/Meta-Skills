# `gcloud vmware private-clouds upgrades`

Manage upgrades in Google Cloud VMware Engine. Back to [index](index.md).

### `describe`

Describe a Google Cloud VMware Engine upgrades.

```bash
gcloud vmware private-clouds upgrades describe UPGRADE
gcloud vmware private-clouds upgrades describe my-upgrade --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds upgrades describe my-upgrade --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

### `list`

List upgrades for a Google Cloud VMware Engine private cloud.

```bash
gcloud vmware private-clouds upgrades list --private-cloud
gcloud vmware private-clouds upgrades list --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds upgrades list --private-cloud=my-private-cloud
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
