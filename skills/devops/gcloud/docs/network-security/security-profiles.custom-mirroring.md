# `gcloud network-security security-profiles custom-mirroring`

Manage Security Profiles - Custom Mirroring Profile. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Custom Mirroring Profile.

```bash
gcloud network-security security-profiles custom-mirroring create SECURITY_PROFILE --mirroring-endpoint-group
gcloud network-security security-profiles custom-mirroring create mirroring-profile --description="A Mirroring Profile"                 --mirroring-endpoint-group=projects/my-project/locations/global/mirroringEndpointGroups/my-mep
```

- `--mirroring-endpoint-group`: ID of the mirroring endpoint group or fully qualified identifier for the…
- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--description`: Brief description of the security profile

Flags: `--async`, `--labels`, `--mirroring-endpoint-group-location`, `--mirroring-endpoint-group-project`, `--organization`

### `delete`  ⚠️ write

Delete a Custom Mirroring Profile.

```bash
gcloud network-security security-profiles custom-mirroring delete SECURITY_PROFILE
gcloud network-security security-profiles custom-mirroring delete my-security-profile
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--async`, `--organization`

### `describe`

Describe a Custom Mirroring Profile.

```bash
gcloud network-security security-profiles custom-mirroring describe SECURITY_PROFILE
gcloud network-security security-profiles custom-mirroring describe my-mirroring-sp --organization=1234 --location=global
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…

### `list`

List Custom Mirroring Security Profiles.

```bash
gcloud network-security security-profiles custom-mirroring list
gcloud network-security security-profiles custom-mirroring list --organization=12345 --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: Organization ID of the location. To set the `organization` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a Custom Mirroring Profile.

```bash
gcloud network-security security-profiles custom-mirroring update SECURITY_PROFILE
gcloud network-security security-profiles custom-mirroring update mirroring-profile --description="A new description"               --organization=1234567890 --location=global
gcloud network-security security-profiles custom-mirroring update mirroring-profile --update-labels=key1=value1,key2=value2                --delete-labels=key3,key4               --organization=1234567890 --location=glob
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--description`: Brief description of the security profile
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--async` (+2 more: `--help`)
