# `gcloud iam oauth-clients`

Create and manage OAuth clients. Back to [index](index.md).

### `create`  ⚠️ write

Create an OAuth client.

```bash
gcloud iam oauth-clients create OAUTH_CLIENT --allowed-grant-types --allowed-redirect-uris --allowed-scopes --client-type
gcloud iam oauth-clients create my-oauth-client --location="global" --client-type="confidential-client" --display-name="My oauth client" --description="My oauth client description" --disabled --allowed-grant-types="authorization-code-grant,refresh-token-grant" --allowed-scopes="https://www.googleapis.com/auth/cloud-platform,openid" --allowed-redirect-uris="https://example.com"
```

- `--client-type`: The type of OAuth client. _CLIENT_TYPE_ must be one of: *confidential-client*,…
- `--allowed-grant-types`: A list of OAuth grant types that are allowed for the OAuth client. The…
- `--allowed-scopes`: A list of scopes that the OAuth client is allowed to request during OAuth…
- `--allowed-redirect-uris`: A list of redirect uris that is allowed for redirecting when the authorization…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--description`, `--disabled`, `--display-name`

### `delete`  ⚠️ write

Delete an OAuth client.

```bash
gcloud iam oauth-clients delete OAUTH_CLIENT
gcloud iam oauth-clients delete my-oauth-client --location="global"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `describe`

Describe an OAuth client.

```bash
gcloud iam oauth-clients describe OAUTH_CLIENT
gcloud iam oauth-clients describe my-oauth-client --location="global"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `list`

List OAuth clients.

```bash
gcloud iam oauth-clients list --location
gcloud iam oauth-clients list --location="global" --show-deleted
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--show-deleted`: Whether to return soft-deleted OAuth clients.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `undelete`  ⚠️ write

Undelete an OAuth client.

```bash
gcloud iam oauth-clients undelete OAUTH_CLIENT
gcloud iam oauth-clients undelete my-oauth-client --location="global"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `update`  ⚠️ write

Update an OAuth client.

```bash
gcloud iam oauth-clients update OAUTH_CLIENT
gcloud iam oauth-clients update my-oauth-client --location="global" --display-name="My oauth client" --description="My oauth client description" --disabled --allowed-grant-types="authorization-code-grant,refresh-token-grant" --allowed-scopes="https://www.googleapis.com/auth/cloud-platform,openid" --allowed-redirect-uris="http://localhost/"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--display-name`: A display name for the OAuth client. Cannot exceed 32 characters.
- `--description`: A description of the OAuth client. Cannot exceed 256 characters.
- `--disabled`: Disables the OAuth client. You cannot use a disabled OAuth client for login.…
- `--allowed-grant-types`: A list of OAuth grant types that are allowed for the OAuth client. The…

Flags: `--allowed-redirect-uris`, `--allowed-scopes`
