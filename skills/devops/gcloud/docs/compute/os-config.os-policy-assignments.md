# `gcloud compute os-config os-policy-assignments`

Manage OS policy assignments. Back to [index](index.md).

### `create`  ⚠️ write

Create an OS policy assignment.

```bash
gcloud compute os-config os-policy-assignments create OS_POLICY_ASSIGNMENT --file
```

- `--file`: Absolute path to the OS policy assignment file on your local client. File must…
- `--location`: Location of the OS policy assignment. To set the `location` attribute: *…

Flags: `--async`, `--endpoint-mode`

### `delete`  ⚠️ write

Delete an OS policy assignment.

```bash
gcloud compute os-config os-policy-assignments delete OS_POLICY_ASSIGNMENT
```

- `--location`: Location of the OS policy assignment. To set the `location` attribute: *…

Flags: `--async`, `--endpoint-mode`

### `describe`

Describe an OS policy assignment.

```bash
gcloud compute os-config os-policy-assignments describe OS_POLICY_ASSIGNMENT
```

- `--location`: Location of the OS policy assignment. To set the `location` attribute: *…

Flags: `--endpoint-mode`

### `list`

List OS policy assignments for a specified location.

```bash
gcloud compute os-config os-policy-assignments list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-revisions`

List the revisions of an OS policy assignment.

```bash
gcloud compute os-config os-policy-assignments list-revisions OS_POLICY_ASSIGNMENT
```

- `--location`: Location of the OS policy assignment. To set the `location` attribute: *…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an OS policy assignment.

```bash
gcloud compute os-config os-policy-assignments update OS_POLICY_ASSIGNMENT --file
```

- `--file`: Absolute path to the OS policy assignment file on your local client. File must…
- `--location`: Location of the OS policy assignment. To set the `location` attribute: *…

Flags: `--allow-missing`, `--async`, `--endpoint-mode`
