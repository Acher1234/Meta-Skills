# `gcloud network-security security-profiles threat-prevention`

Manage Security Profiles - Threat Prevention Profile. Back to [index](index.md).

### `add-override`  ⚠️ write

Add overrides to Threat Prevention Profile.

```bash
gcloud network-security security-profiles threat-prevention add-override SECURITY_PROFILE --action (--antivirus \| --severities \| --threat-ids)
gcloud network-security security-profiles threat-prevention add-override my-security-profile --severities=MEDIUM --action=ALLOW
```

- `--antivirus`: List of comma-separated protocols where each value in the list indicates the…
- `--threat-ids`: List of comma-separated threat identifiers where each identifier in the list…
- `--severities`: List of comma-separated severities where each value in the list indicates the…
- `--action`: Action associated with antivirus, severity, or threat-id. _ACTION_ must be one…
- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--async`, `--organization` (+3 more: `--help`)

### `create`  ⚠️ write

Create a new Threat Prevention Profile.

```bash
gcloud network-security security-profiles threat-prevention create SECURITY_PROFILE
gcloud network-security security-profiles threat-prevention create my-security-profile --description="New Security Profile"
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--description`: Brief description of the security profile

Flags: `--async`, `--labels`, `--organization`

### `delete`  ⚠️ write

Delete a Threat Prevention Profile.

```bash
gcloud network-security security-profiles threat-prevention delete SECURITY_PROFILE
gcloud network-security security-profiles threat-prevention delete my-security-profile
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--async`, `--organization`

### `delete-override`  ⚠️ write

Delete overrides of Threat Prevention Profile.

```bash
gcloud network-security security-profiles threat-prevention delete-override SECURITY_PROFILE (--antivirus \| --severities \| --threat-ids)
gcloud network-security security-profiles threat-prevention delete-override my-security-profile --severities=MEDIUM
```

- `--antivirus`: List of comma-separated protocols where each value in the list indicates the…
- `--threat-ids`: List of comma-separated threat identifiers where each identifier in the list…
- `--severities`: List of comma-separated severities where each value in the list indicates the…
- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--async`, `--organization` (+3 more: `--help`)

### `describe`

Describe a Threat Prevention Security Profile.

```bash
gcloud network-security security-profiles threat-prevention describe SECURITY_PROFILE
gcloud network-security security-profiles threat-prevention describe my-security-profile --organization=1234 --location=global
gcloud network-security security-profiles threat-prevention describe my-security-profile --project=my-project --location=global
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…
- `--organization`: Organization ID to which the changes should apply. To set the `organization`…

### `list`

List Threat Prevention Security Profiles.

```bash
gcloud network-security security-profiles threat-prevention list --location
gcloud network-security security-profiles threat-prevention list --organization=12345 --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: Organization ID of the location. To set the `organization` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-overrides`

List overrides of Threat Prevention Profile.

```bash
gcloud network-security security-profiles threat-prevention list-overrides SECURITY_PROFILE
gcloud network-security security-profiles threat-prevention list-overrides my-security-profile
```

- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--organization`

### `update-override`  ⚠️ write

Update Overrides of Threat Prevention Profile.

```bash
gcloud network-security security-profiles threat-prevention update-override SECURITY_PROFILE --action (--antivirus \| --severities \| --threat-ids)
gcloud network-security security-profiles threat-prevention update-override my-security-profile --severities=MEDIUM --action=ALLOW
```

- `--antivirus`: List of comma-separated protocols where each value in the list indicates the…
- `--threat-ids`: List of comma-separated threat identifiers where each identifier in the list…
- `--severities`: List of comma-separated severities where each value in the list indicates the…
- `--action`: Action associated with antivirus, severity, or threat-id. _ACTION_ must be one…
- `--location`: Location of the security profile. To set the `location` attribute: * provide…

Flags: `--async`, `--organization` (+3 more: `--help`)
