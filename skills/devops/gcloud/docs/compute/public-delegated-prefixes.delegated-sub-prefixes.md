# `gcloud compute public-delegated-prefixes delegated-sub-prefixes`

Manage delegated sub prefixes. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Compute Engine delegated sub prefix.

```bash
gcloud compute public-delegated-prefixes delegated-sub-prefixes create NAME --public-delegated-prefix
gcloud compute public-delegated-prefixes delegated-sub-prefixes create my-sub-prefix --range=120.120.10.128/28 --public-delegated-prefix=my-pdp --global-public-delegated-prefix
gcloud compute public-delegated-prefixes delegated-sub-prefixes create my-sub-prefix --range=120.120.10.128/30 --create-addresses --public-delegated-prefix=my-pdp --public-delegated-prefix-region=us-east1
```

- `--public-delegated-prefix`: Name of the public delegated prefix to create the delegate sub prefix for.
- `--range`: IPv4 range from this public delegated prefix that should be delegated, in CIDR…
- `--global-public-delegated-prefix`: If set, the public delegated prefix is global.
- `--create-addresses`: Specify if the sub prefix is delegated to create address resources in the…
- `--public-delegated-prefix-region`: Region of the public delegated prefix to create the delegate sub prefix for.…

Flags: `--allocatable-prefix-length`, `--delegatee-project`, `--description`, `--mode`

### `delete`  ⚠️ write

Deletes a Compute Engine delegated sub prefix.

```bash
gcloud compute public-delegated-prefixes delegated-sub-prefixes delete NAME --public-delegated-prefix
gcloud compute public-delegated-prefixes delegated-sub-prefixes delete my-sub-prefix --public-delegated-prefix=my-pdp --global-public-delegated-prefix
gcloud compute public-delegated-prefixes delegated-sub-prefixes delete my-sub-prefix --public-delegated-prefix=my-pdp --public-delegated-prefix-region=us-east1
```

- `--public-delegated-prefix`: Name of the public delegated prefix to delete the delegate sub prefix for.
- `--global-public-delegated-prefix`: If set, the public delegated prefix is global.
- `--public-delegated-prefix-region`: Region of the public delegated prefix to delete the delegate sub prefix for.…
