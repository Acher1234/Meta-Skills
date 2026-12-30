# `gcloud network-connectivity policy-based-routes`

Manage Policy-based Routes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new policy-based route.

```bash
gcloud network-connectivity policy-based-routes create POLICY_BASED_ROUTE --network
gcloud network-connectivity policy-based-routes create my-pbr --network="projects/my-project/global/networks/default" --next-hop-ilb-ip=10.0.0.1
```

- `--network`: Fully-qualified URL of the network that this route applies to. E.g.…
- `--next-hop-ilb-ip`: IP of a global access enabled L4 ILB that should be the next hop to handle…

Flags: `--async`, `--description`, `--destination-range`, `--interconnect-attachment-region`, `--ip-protocol`, `--labels`, `--next-hop-other-routes`, `--priority`, `--protocol-version`, `--source-range`, `--tags`

### `delete`  ⚠️ write

Delete a policy-based route.

```bash
gcloud network-connectivity policy-based-routes delete POLICY_BASED_ROUTE
gcloud network-connectivity policy-based-routes delete my-pbr
```

Flags: `--async`

### `describe`

Describe a policy-based route.

```bash
gcloud network-connectivity policy-based-routes describe POLICY_BASED_ROUTE
gcloud network-connectivity policy-based-routes describe my-pbr
```

### `list`

List policy-based routes.

```bash
gcloud network-connectivity policy-based-routes list
gcloud network-connectivity policy-based-routes list my-pbr
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
