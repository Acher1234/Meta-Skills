# `gcloud network-security security-profiles url-filtering`

Security Profiles - Url Filtering Profile commands. Back to [index](index.md).

### `create`  ⚠️ write

Create a new URL Filtering Profile.

```bash
gcloud network-security security-profiles url-filtering create SECURITY_PROFILE
gcloud network-security security-profiles url-filtering create my-urlf-security-profile --description="New URLF Security Profile"
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--description`: Brief description of the security profile

Flags: `--async`, `--labels`, `--organization`

### `delete`  ⚠️ write

Delete a URL Filtering Profile.

```bash
gcloud network-security security-profiles url-filtering delete SECURITY_PROFILE
gcloud network-security security-profiles url-filtering delete my-security-profile
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--async`, `--organization`

### `describe`

Describe a URL Filtering Profile.

```bash
gcloud network-security security-profiles url-filtering describe SECURITY_PROFILE
gcloud network-security security-profiles url-filtering describe my-urlf-sp --organization=1234 --location=global
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…

### `list`

List URL Filtering Security Profiles.

```bash
gcloud network-security security-profiles url-filtering list --location
gcloud network-security security-profiles url-filtering list --organization=12345 --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: Organization ID of the location. To set the `organization` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
