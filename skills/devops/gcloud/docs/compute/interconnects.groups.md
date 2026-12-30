# `gcloud compute interconnects groups`

Create or manipulate interconnect groups. Back to [index](index.md).

### `add-members`  ⚠️ write

Add member interconnects to a Compute Engine interconnect group.

```bash
gcloud compute interconnects groups add-members NAME --interconnects
gcloud compute interconnects groups add-members example-interconnect-group
```

- `--interconnects`: Member interconnects to add to or remove from the interconnect group.

### `create`  ⚠️ write

Create a Compute Engine interconnect group.

```bash
gcloud compute interconnects groups create NAME --intended-topology-capability
gcloud compute interconnects groups create example-interconnect-group
gcloud compute interconnects groups create example-interconnect-group
```

- `--intended-topology-capability`: The reliability the user intends this group to be capable of, in terms of the…

Flags: `--description`, `--interconnects`

### `create-members`  ⚠️ write

Create new member interconnects in a Compute Engine interconnect group.

```bash
gcloud compute interconnects groups create-members NAME --interconnect
gcloud compute interconnects groups create-members example-interconnect-group --interconnect-type=DEDICATED
```

- `--interconnect`: New member interconnects to create in the interconnect group. To create…
- `--interconnect-type`: Type of the interconnect. _INTERCONNECT_TYPE_ must be one of: *DEDICATED*:::…

Flags: `--admin-enabled`, `--customer-name`, `--description`, `--facility`, `--intent-mismatch-behavior`, `--link-type`, `--noc-contact-email`, `--remote-location`, `--requested-features`, `--requested-link-count`

### `delete`  ⚠️ write

Delete Compute Engine interconnect groups.

```bash
gcloud compute interconnects groups delete NAME …
gcloud compute interconnects groups delete example-interconnect-group"
```

### `describe`

Describe a Compute Engine interconnect group.

```bash
gcloud compute interconnects groups describe NAME
gcloud compute interconnects groups describe example-interconnect-group
```

### `get-operational-status`

Get the operational status of a Compute Engine interconnect group.

```bash
gcloud compute interconnects groups get-operational-status NAME
gcloud compute interconnects groups get-operational-status example-interconnect-group
```

### `list`

List interconnect groups.

```bash
gcloud compute interconnects groups list
gcloud compute interconnects groups list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-members`  ⚠️ write

Remove member interconnects from a Compute Engine interconnect group.

```bash
gcloud compute interconnects groups remove-members NAME --interconnects
gcloud compute interconnects groups remove-members example-interconnect-group
```

- `--interconnects`: Member interconnects to add to or remove from the interconnect group.

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine interconnect group.

```bash
gcloud compute interconnects groups set-iam-policy INTERCONNECT_GROUP POLICY_FILE
gcloud compute interconnects groups set-iam-policy my-interconnect-group policy.json
```

### `test-iam-permissions`

Test IAM permissions for a Compute Engine interconnect group.

```bash
gcloud compute interconnects groups test-iam-permissions INTERCONNECT_GROUP --permissions
gcloud compute interconnects groups test-iam-permissions my-interconnect-group --permissions=compute.interconnectGroups.get
```

- `--permissions`: Permissions to be tested.

### `update`  ⚠️ write

Update a Compute Engine interconnect group.

```bash
gcloud compute interconnects groups update NAME
gcloud compute interconnects groups update example-interconnect-group
gcloud compute interconnects groups update example-interconnect-group
```

Flags: `--description`, `--intended-topology-capability`, `--interconnects` (+1 more: `--help`)
