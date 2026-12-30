# `gcloud pam grants`

Manage Privileged Access Manager (PAM) grants. Back to [index](index.md).

### `approve`  ⚠️ write

Approve a Privileged Access Manager (PAM) grant.

```bash
gcloud pam grants approve GRANT
gcloud pam grants approve GRANT_NAME --reason="approval reason"
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…
- `--reason`: Reason for approving the grant.

Flags: `--entitlement`, `--folder`, `--organization`

### `create`  ⚠️ write

Create a new Privileged Access Manager (PAM) grant.

```bash
gcloud pam grants create --entitlement --requested-duration
gcloud pam grants create --entitlement=ENTITLEMENT_NAME --requested-duration=5400s --justification="some justification" --additional-email-recipients=abc@example.com,xyz@example.com
```

- `--entitlement`: ID of the entitlement or fully qualified identifier for the entitlement. To…
- `--requested-duration`: Duration of the grant being created.
- `--location`: The resource location To set the `location` attribute: * provide the argument…
- `--justification`: Justification for the grant.
- `--additional-email-recipients`: Additional email addresses that are notified for all actions performed on the…

Flags: `--folder`, `--organization`

### `deny`  ⚠️ write

Deny a Privileged Access Manager (PAM) grant.

```bash
gcloud pam grants deny GRANT
gcloud pam grants deny GRANT_NAME --reason="denial reason"
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…
- `--reason`: Reason for denying the grant.

Flags: `--entitlement`, `--folder`, `--organization`

### `describe`

Show details of a Privileged Access Manager (PAM) grant.

```bash
gcloud pam grants describe GRANT
gcloud pam grants describe GRANT_NAME
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…

Flags: `--entitlement`, `--folder`, `--organization`

### `list`

List all Privileged Access Manager (PAM) grants associated with an entitlement.

```bash
gcloud pam grants list --entitlement
gcloud pam grants list --entitlement=ENTITLEMENT_NAME
```

- `--entitlement`: ID of the entitlement or fully qualified identifier for the entitlement. To…
- `--location`: The resource location To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--sort-by`

### `revoke`  ⚠️ write

Revoke a Privileged Access Manager (PAM) grant.

```bash
gcloud pam grants revoke GRANT
gcloud pam grants revoke GRANT_NAME --reason="revoke reason"
```

- `--location`: The resource location To set the `location` attribute: * provide the argument…
- `--reason`: Reason for revoking the grant.

Flags: `--async`, `--entitlement`, `--folder`, `--organization`

### `search`

Search for and list all Privileged Access Manager (PAM) grants you have created, have approved, or can approve.

```bash
gcloud pam grants search --caller-relationship --entitlement
gcloud pam grants search --entitlement=ENTITLEMENT_NAME --caller-relationship=had-created
gcloud pam grants search --entitlement=ENTITLEMENT_NAME --caller-relationship=had-approved
```

- `--entitlement`: ID of the entitlement or fully qualified identifier for the entitlement. To…
- `--caller-relationship`: Whether to return grants you have created, have approved, or can approve.…
- `--location`: The resource location To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--sort-by`
