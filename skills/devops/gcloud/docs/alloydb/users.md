# `gcloud alloydb users`

Provide commands for managing AlloyDB users. Back to [index](index.md).

### `create`  ⚠️ write

Creates a user in a given cluster.

```bash
gcloud alloydb users create USERNAME --cluster --region
gcloud alloydb users create my-username --cluster=my-cluster --region=us-central1 --password=postgres
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID
- `--password`: Password for this database user.

Flags: `--db-roles`, `--keep-extra-roles`, `--superuser`, `--type`

### `delete`  ⚠️ write

Deletes an AlloyDB user in a given cluster.

```bash
gcloud alloydb users delete USERNAME --cluster --region
gcloud alloydb users delete my-username --cluster=my-cluster --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID

### `list`

Lists AlloyDB users in a given cluster.

```bash
gcloud alloydb users list --cluster --region
gcloud alloydb users list --cluster=my-cluster --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-password`  ⚠️ write

Update an AlloyDB user's password within a given cluster and region.

```bash
gcloud alloydb users set-password USERNAME --cluster --password --region
gcloud alloydb users set-password my-username --cluster=my-cluster --region=us-central1 --password=postgres
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID
- `--password`: Password for this database user.

### `set-roles`  ⚠️ write

Update an AlloyDB user's database roles within a given cluster and region.

```bash
gcloud alloydb users set-roles USERNAME --cluster --db-roles --region
gcloud alloydb users set-roles my-username --cluster=my-cluster --region=us-central1 --db-roles=role1,role2
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID
- `--db-roles`: Comma separated list of database roles this new user will be granted upon…

Flags: `--keep-extra-roles`

### `set-superuser`  ⚠️ write

Update an AlloyDB user's superuser role within a given cluster and region.

```bash
gcloud alloydb users set-superuser USERNAME --cluster --region --superuser
gcloud alloydb users set-superuser my-username --cluster=my-cluster --region=us-central1 --superuser=true/false
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID
- `--superuser`: If true, user will have AlloyDB superuser privileges
