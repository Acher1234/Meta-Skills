# `gcloud iam workforce-pools installed-apps`

Create and manage Workforce Pool Installed Apps. Back to [index](index.md).

### `create`  ⚠️ write

Create a workforce pool installed app.

```bash
gcloud iam workforce-pools installed-apps create INSTALLED_APP --all-scopes-granted --client-id
gcloud iam workforce-pools installed-apps create my-installed-app --workforce-pool="my-workforce-pool" --location="global" --client-id="my-client-id" --all-scopes-granted --display-name="My Installed App" --description="My Installed App description"
```

- `--client-id`: OAuth client ID of the app to be installed.
- `--all-scopes-granted`: Whether all scopes supported by Workforce Identity Federation are granted for…
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--display-name`: Display name for the workforce pool installed app. Cannot exceed 32 characters…

Flags: `--description`

### `delete`  ⚠️ write

Delete a workforce pool installed app.

```bash
gcloud iam workforce-pools installed-apps delete INSTALLED_APP
gcloud iam workforce-pools installed-apps delete my-installed-app --workforce-pool="my-workforce-pool" --location="global"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…

### `describe`

Describe a workforce pool installed app.

```bash
gcloud iam workforce-pools installed-apps describe INSTALLED_APP
gcloud iam workforce-pools installed-apps describe my-installed-app --workforce-pool="my-workforce-pool" --location="global"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…

### `list`

List workforce pool installed apps.

```bash
gcloud iam workforce-pools installed-apps list --workforce-pool
gcloud iam workforce-pools installed-apps list --workforce-pool="my-workforce-pool" --location="global" --show-deleted
```

- `--workforce-pool`: ID of the workforce pool or fully qualified identifier for the workforce pool.…
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--show-deleted`: Show soft-deleted workforce pool installed apps by specifying this flag.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `undelete`  ⚠️ write

Undelete a workforce pool installed app.

```bash
gcloud iam workforce-pools installed-apps undelete INSTALLED_APP
gcloud iam workforce-pools installed-apps undelete my-installed-app --workforce-pool="my-workforce-pool" --location="global"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…

### `update`  ⚠️ write

Update a workforce pool installed app.

```bash
gcloud iam workforce-pools installed-apps update INSTALLED_APP
gcloud iam workforce-pools installed-apps update my-installed-app --workforce-pool="my-workforce-pool" --location="global" --description="My Installed App description" --display-name="My Installed App"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--description`: Description of the workforce pool installed app. Cannot exceed 256 characters…
- `--display-name`: Display name for the workforce pool installed app. Cannot exceed 32 characters…

Flags: `--all-scopes-granted`
