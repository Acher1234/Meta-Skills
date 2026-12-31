# `gcloud network-security security-profiles`

Manage Network Security - Security Profiles. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Security Profile.

```bash
gcloud network-security security-profiles delete SECURITY_PROFILE
gcloud network-security security-profiles delete my-security-profile
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--async`, `--organization`

### `describe`

Describe a Security Profile.

```bash
gcloud network-security security-profiles describe SECURITY_PROFILE
gcloud network-security security-profiles describe my-security-profile --organization=1234 --location=global
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…

### `export`

Export Security Profile.

```bash
gcloud network-security security-profiles export SECURITY_PROFILE
gcloud network-security security-profiles export my-security-profile --organization=1234 --location=global --destination=my-security-profile.yaml
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…

### `import`  ⚠️ write

Import Security Profile.

```bash
gcloud network-security security-profiles import SECURITY_PROFILE
gcloud network-security security-profiles import my-security-profile --organization=1234 --location=global --source=my-security-profile.yaml
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…

Flags: `--async`

### `list`

List Security Profiles.

```bash
gcloud network-security security-profiles list --location
gcloud network-security security-profiles list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`
