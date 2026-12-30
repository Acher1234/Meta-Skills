# `gcloud compute interconnects attachments groups`

Create or manipulate interconnect attachment groups. Back to [index](index.md).

### `add-members`  ⚠️ write

Add member interconnect attachments to a Compute Engine interconnect attachment group.

```bash
gcloud compute interconnects attachments groups add-members NAME --attachments
gcloud compute interconnects attachments groups add-members example-attachment-group
```

- `--attachments`: Member interconnect attachments to add to or remove from the interconnect…

### `create`  ⚠️ write

Create a Compute Engine interconnect attachment group.

```bash
gcloud compute interconnects attachments groups create NAME --intended-availability-sla
gcloud compute interconnects attachments groups create example-attachment-group
gcloud compute interconnects attachments groups create example-attachment-group
```

- `--intended-availability-sla`: The availability SLA that the user intends this group to support.

Flags: `--attachments`, `--description`

### `delete`  ⚠️ write

Delete Compute Engine interconnect attachment groups.

```bash
gcloud compute interconnects attachments groups delete NAME …
gcloud compute interconnects attachments groups delete example-attachment-group"
```

### `describe`

Describe a Compute Engine interconnect attachment group.

```bash
gcloud compute interconnects attachments groups describe NAME
gcloud compute interconnects attachments groups describe example-attachment-group
```

### `get-operational-status`

Get the operational status of a Compute Engine interconnect attachment group.

```bash
gcloud compute interconnects attachments groups get-operational-status NAME
gcloud compute interconnects attachments groups get-operational-status example-attachment-group
```

### `list`

List interconnect attachment groups.

```bash
gcloud compute interconnects attachments groups list
gcloud compute interconnects attachments groups list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-members`  ⚠️ write

Remove member interconnect attachments from a Compute Engine interconnect attachment group.

```bash
gcloud compute interconnects attachments groups remove-members NAME --attachments
gcloud compute interconnects attachments groups remove-members example-attachment-group
```

- `--attachments`: Member interconnect attachments to add to or remove from the interconnect…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine interconnect attachment group.

```bash
gcloud compute interconnects attachments groups set-iam-policy INTERCONNECT_ATTACHMENT_GROUP POLICY_FILE
gcloud compute interconnects attachments groups set-iam-policy my-interconnect-attachment-group policy.json
```

### `test-iam-permissions`

Test IAM permissions for a Compute Engine interconnect attachment group.

```bash
gcloud compute interconnects attachments groups test-iam-permissions INTERCONNECT_ATTACHMENT_GROUP --permissions
gcloud compute interconnects attachments groups test-iam-permissions my-interconnect-attachment-group --permissions=compute.interconnectAttachmentGroups.get
```

- `--permissions`: Permissions to be tested.

### `update`  ⚠️ write

Update a Compute Engine interconnect attachment group.

```bash
gcloud compute interconnects attachments groups update NAME
gcloud compute interconnects attachments groups update example-attachment-group
gcloud compute interconnects attachments groups update example-attachment-group
```

Flags: `--attachments`, `--description`, `--intended-availability-sla` (+1 more: `--help`)
