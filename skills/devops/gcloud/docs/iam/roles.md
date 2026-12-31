# `gcloud iam roles`

Create and manipulate roles. Back to [index](index.md).

### `copy`  ⚠️ write

Create a role from an existing role.

```bash
gcloud iam roles copy
gcloud iam roles copy --source="roles/spanner.databaseAdmin" --destination=CustomViewer --dest-organization=1234567
gcloud iam roles copy --source="roles/spanner.databaseAdmin" --destination=CustomSpannerDbAdmin --dest-project=PROJECT_ID
```

- `--source`: The source role ID. For predefined roles, for example: roles/viewer. For…
- `--destination`: The destination role ID for the new custom role. For example: viewer.
- `--dest-organization`: The organization of the destination role.
- `--dest-project`: The project of the destination role.

Flags: `--source-organization`, `--source-project`

### `create`  ⚠️ write

Create a custom role for a project or an organization.

```bash
gcloud iam roles create ROLE_ID (--organization \| --project)
gcloud iam roles create ProjectUpdater --organization=12345 --file=role_file_path
gcloud iam roles create ProjectUpdater --project=myproject --title=ProjectUpdater --description="Have access to get and update the project" --permissions=resourcemanager.projects.get,resourcemanager.projects.update
```

- `--organization`: Organization of the role you want to create.
- `--project`: Project of the role you want to create. The Google Cloud project ID to use for…
- `--file`: The JSON or YAML file with the IAM Role to create. See…
- `--title`: The title of the role you want to create.
- `--description`: The description of the role you want to create.

Flags: `--permissions`, `--stage`

### `delete`

Delete a custom role from an organization or a project.

```bash
gcloud iam roles delete ROLE_ID (--organization \| --project)
gcloud iam roles delete ProjectUpdater --organization=1234567
gcloud iam roles delete ProjectUpdater --project=myproject
```

- `--organization`: Organization of the role you want to delete.
- `--project`: Project of the role you want to delete. The Google Cloud project ID to use for…

### `describe`

Show metadata for a role.

```bash
gcloud iam roles describe ROLE_ID
```

Flags: `--organization`, `--project`

### `list`

List predefined roles, or the custom roles for an organization or project.

```bash
gcloud iam roles list
```

Flags: `--filter`, `--limit`, `--organization`, `--project`, `--show-deleted`, `--sort-by`

### `undelete`

Undelete a custom role from an organization or a project.

```bash
gcloud iam roles undelete ROLE_ID (--organization \| --project)
```

- `--organization`: Organization of the role you want to undelete.
- `--project`: Project of the role you want to undelete. The Google Cloud project ID to use…

### `update`  ⚠️ write

Update an IAM custom role.

```bash
gcloud iam roles update ROLE_ID (--organization \| --project)
gcloud iam roles update ProjectUpdater --organization=123 --file=role_file_path
gcloud iam roles update ProjectUpdater --project=myproject --permissions=permission1,permission2
```

- `--organization`: Organization of the role you want to update.
- `--project`: Project of the role you want to update. The Google Cloud project ID to use for…
- `--file`: The YAML file you want to use to update a role. Can not be specified with…
- `--permissions`: The permissions of the role you want to set. Use commas to separate them.

Flags: `--description`, `--stage`, `--title` (+2 more: `--help`)
