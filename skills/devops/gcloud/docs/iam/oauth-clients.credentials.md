# `gcloud iam oauth-clients credentials`

Create and manage OAuth client credentials. Back to [index](index.md).

### `create`  ⚠️ write

Create an OAuth client credential.

```bash
gcloud iam oauth-clients credentials create CREDENTIAL
gcloud iam oauth-clients credentials create my-oauth-client-credential --location="global" --oauth-client="my-oauth-client" --display-name="My OAuth client credential" --disabled
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--oauth-client`: ID to use for the OAuth client, which becomes the final component of the…
- `--display-name`: A display name for the OAuth client credential. Cannot exceed 32 characters.
- `--disabled`: Disables the OAuth client credential. You cannot use a disabled OAuth client…

### `delete`  ⚠️ write

Delete an OAuth client credential.

```bash
gcloud iam oauth-clients credentials delete CREDENTIAL
gcloud iam oauth-clients credentials delete my-oauth-client-credential --location="global" --oauth-client="my-oauth-client"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--oauth-client`: ID to use for the OAuth client, which becomes the final component of the…

### `describe`

Describe an OAuth client credential.

```bash
gcloud iam oauth-clients credentials describe CREDENTIAL
gcloud iam oauth-clients credentials describe my-oauth-client-credential --location="global" --oauth-client="my-oauth-client"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--oauth-client`: ID to use for the OAuth client, which becomes the final component of the…

### `list`

List OAuth client credentials.

```bash
gcloud iam oauth-clients credentials list --oauth-client
gcloud iam oauth-clients credentials list --location="global" --oauth-client="my-oauth-client"
```

- `--oauth-client`: ID of the oauth client or fully qualified identifier for the oauth client. To…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--sort-by`

### `update`  ⚠️ write

Update an OAuth client credential.

```bash
gcloud iam oauth-clients credentials update CREDENTIAL
gcloud iam oauth-clients credentials update my-oauth-client-credential --location="global" --oauth-client="my-oauth-client" --display-name="My OAuth client credential" --disabled
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--oauth-client`: ID to use for the OAuth client, which becomes the final component of the…
- `--display-name`: A display name for the OAuth client credential. Cannot exceed 32 characters.
- `--disabled`: Disables the OAuth client credential. You cannot use a disabled OAuth client…
