# `gcloud container binauthz attestors`

Create and manage Google Binary Authorization Attestors. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Binary Authorization attestor.

```bash
gcloud container binauthz attestors add-iam-policy-binding ATTESTOR --member --role
gcloud container binauthz attestors add-iam-policy-binding my_attestor --member='user:test-user@gmail.com' --role='roles/binaryauthorization.attestorsEditor'
gcloud container binauthz attestors add-iam-policy-binding my_attestor --member='user:test-user@gmail.com' --role='roles/binaryauthorization.attestorsEditor' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create an Attestor.

```bash
gcloud container binauthz attestors create ATTESTOR --attestation-authority-note
gcloud container binauthz attestors create         my_new_attestor --attestation-authority-note=my_note         --attestation-authority-note-project=my_proj
```

- `--attestation-authority-note`: ID of the note or fully qualified identifier for the note. To set the `note`…
- `--attestation-authority-note-project`: The Container Analysis project for the note. To set the `project` attribute: *…

Flags: `--description`

### `delete`  ⚠️ write

Delete an Attestor.

```bash
gcloud container binauthz attestors delete ATTESTOR
```

### `describe`

Describe an Attestor.

```bash
gcloud container binauthz attestors describe ATTESTOR
```

### `get-iam-policy`

Get the IAM policy for an attestor.

```bash
gcloud container binauthz attestors get-iam-policy ATTESTOR
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list`

List Attestors associated with the current project.

```bash
gcloud container binauthz attestors list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Binary Authorization attestor.

```bash
gcloud container binauthz attestors remove-iam-policy-binding ATTESTOR --member --role
gcloud container binauthz attestors remove-iam-policy-binding my_attestor --member='user:test-user@gmail.com' --role='roles/binaryauthorization.attestorsEditor'
gcloud container binauthz attestors remove-iam-policy-binding my_attestor --member='user:test-user@gmail.com' --role='roles/binaryauthorization.attestorsEditor' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for an attestor.

```bash
gcloud container binauthz attestors set-iam-policy ATTESTOR_NAME POLICY_FILE
```

### `update`  ⚠️ write

Update an existing Attestor.

```bash
gcloud container binauthz attestors update ATTESTOR
```

Flags: `--description`
