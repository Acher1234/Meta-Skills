# `gcloud network-security security-profiles custom-intercept`

Manage Security Profiles - Custom Intercept Profile. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Custom Intercept Profile.

```bash
gcloud network-security security-profiles custom-intercept create SECURITY_PROFILE --intercept-endpoint-group
gcloud network-security security-profiles custom-intercept create intercept-profile --description="An Intercept Profile"                 --intercept-endpoint-group=projects/my-project/locations/global/interceptEndpointGroups/my-mep
```

- `--intercept-endpoint-group`: ID of the intercept endpoint group or fully qualified identifier for the…
- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--description`: Brief description of the security profile

Flags: `--async`, `--intercept-endpoint-group-location`, `--intercept-endpoint-group-project`, `--labels`, `--organization`

### `delete`  ⚠️ write

Delete a Custom Intercept Profile.

```bash
gcloud network-security security-profiles custom-intercept delete SECURITY_PROFILE
gcloud network-security security-profiles custom-intercept delete my-security-profile
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--async`, `--organization`

### `describe`

Describe a Custom Intercept Profile.

```bash
gcloud network-security security-profiles custom-intercept describe SECURITY_PROFILE
gcloud network-security security-profiles custom-intercept describe my-intercept-sp --organization=1234 --location=global
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…

### `list`

List Custom Intercept Security Profiles.

```bash
gcloud network-security security-profiles custom-intercept list
gcloud network-security security-profiles custom-intercept list --organization=12345 --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: Organization ID of the location. To set the `organization` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a Custom Intercept Profile.

```bash
gcloud network-security security-profiles custom-intercept update SECURITY_PROFILE
gcloud network-security security-profiles custom-intercept update intercept-profile --description="A new description"               --organization=1234567890 --location=global
gcloud network-security security-profiles custom-intercept update intercept-profile --update-labels=key1=value1,key2=value2                --delete-labels=key3,key4               --organization=1234567890 --location=glob
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--description`: Brief description of the security profile
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--async` (+2 more: `--help`)
