# `gcloud sql users`

Provide commands for managing Cloud SQL users. Back to [index](index.md).

### `assign-roles`  ⚠️ write

Updates a user's database roles in a given instance.

```bash
gcloud sql users assign-roles USERNAME --instance --type
gcloud sql users assign-roles my-user --instance=prod-instance --database-roles=role1,role2 --type=BUILT_IN
gcloud sql users assign-roles my-user --instance=prod-instance --revoke-existing-roles --database-roles=role3,role4 --type=BUILT_IN
```

- `--instance`: Cloud SQL instance ID.
- `--type`: Cloud SQL user's type. It determines the method to authenticate the user…
- `--database-roles`: A comma-separated list of database roles to be assigned to the user. This…
- `--revoke-existing-roles`: A boolean flag for revoking existing database roles from the user. This option…

Flags: `--async`, `--host`

### `create`  ⚠️ write

Creates a user in a given instance.

```bash
gcloud sql users create USERNAME --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`, `--database-roles`, `--host`, `--password`, `--password-policy-allowed-failed-attempts`, `--password-policy-enable-failed-attempts-check`, `--password-policy-enable-password-verification`, `--password-policy-password-expiration-duration`, `--type`

### `delete`  ⚠️ write

Deletes a Cloud SQL user in a given instance.

```bash
gcloud sql users delete USERNAME --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`, `--host`

### `describe`

Retrieves information about a Cloud SQL user in a given instance.

```bash
gcloud sql users describe USERNAME --instance
gcloud sql users describe my-user --host=% --instance=my-instance
```

- `--instance`: Cloud SQL instance ID.
- `--host`: Cloud SQL user's hostname expressed as a specific IP address or address range.…

### `list`

Lists Cloud SQL users in a given instance.

```bash
gcloud sql users list --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-password`  ⚠️ write

Changes a user's password in a given instance.

```bash
gcloud sql users set-password USERNAME --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`, `--discard-dual-password`, `--host`, `--password`, `--prompt-for-password`, `--retain-password`

### `set-password-policy`  ⚠️ write

Replaces a user's password policy in a given instance.

```bash
gcloud sql users set-password-policy USERNAME --instance
gcloud sql users set-password-policy my-user --instance=prod-instance --password-policy-password-expiration-duration=2m
gcloud sql users set-password-policy my-user --instance=prod-instance --clear-password-policy
```

- `--instance`: Cloud SQL instance ID.
- `--password-policy-password-expiration-duration`: Expiration duration after a password is updated, for example, 2d for 2 days.…
- `--clear-password-policy`: Clear the existing password policy. This flag is only available for Postgres.

Flags: `--async`, `--host`, `--password-policy-allowed-failed-attempts`, `--password-policy-enable-failed-attempts-check`, `--password-policy-enable-password-verification`
