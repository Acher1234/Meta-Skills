# `gcloud access-context-manager perimeters dry-run`

Enable management of dry-run mode configuration for Service Perimeters. Back to [index](index.md).

### `create`  ⚠️ write

Create a dry-run mode configuration for a new or existing Service Perimeter.

```bash
gcloud access-context-manager perimeters dry-run create PERIMETER
gcloud access-context-manager perimeters dry-run create my-perimeter --resources="projects/0123456789" --access-levels="accessPolicies/a_policy/accessLevels/a_level" --restricted-services="storage.googleapis.com"
gcloud access-context-manager perimeters dry-run create my-perimeter --perimeter-title="My New Perimeter" --perimeter-description="Perimeter description" --perimeter-type="regular" --perimeter-resources="projects/0123456789" --perimeter-access-levels="accessPolicies/a_policy/accessLevels/a_level" --perimeter-restricted-services="storage.googleapis.com"
```

- `--resources`: Comma-separated list of resources (currently only projects, in the form…
- `--access-levels`: Comma-separated list of IDs for access levels (in the same policy) that an…
- `--restricted-services`: Comma-separated list of services to which the perimeter boundary *does* apply…
- `--perimeter-title`: Short human-readable title for the Service Perimeter.
- `--perimeter-description`: Long-form description of Service Perimeter.

Flags: `--async`, `--egress-policies`, `--enable-vpc-accessible-services`, `--ingress-policies`, `--perimeter-access-levels`, `--perimeter-egress-policies`, `--perimeter-enable-vpc-accessible-services`, `--perimeter-ingress-policies`, `--perimeter-resources`, `--perimeter-restricted-services`, `--perimeter-type`, `--perimeter-vpc-accessible-services`, `--perimeter-vpc-allowed-services`, `--policy`, `--vpc-accessible-services`, `--vpc-allowed-services`

### `delete`  ⚠️ write

Mark the Service Perimeter as deleted in the dry-run mode.

```bash
gcloud access-context-manager perimeters dry-run delete PERIMETER
gcloud access-context-manager perimeters dry-run delete my-perimeter
```

Flags: `--async`, `--policy`

### `describe`

Display the dry-run mode configuration for a Service Perimeter.

```bash
gcloud access-context-manager perimeters dry-run describe PERIMETER
gcloud access-context-manager perimeters dry-run describe my-perimeter
```

Flags: `--policy`

### `drop`  ⚠️ write

Reset the dry-run mode configuration of a Service Perimeter.

```bash
gcloud access-context-manager perimeters dry-run drop PERIMETER
gcloud access-context-manager perimeters dry-run drop my-perimeter
```

Flags: `--async`, `--policy`

### `enforce`  ⚠️ write

Enforces a Service Perimeter's dry-run configuration.

```bash
gcloud access-context-manager perimeters dry-run enforce PERIMETER
gcloud access-context-manager perimeters dry-run enforce my-perimeter
```

Flags: `--async`, `--policy`

### `enforce-all`  ⚠️ write

Enforces the dry-run mode configuration for all Service Perimeters.

```bash
gcloud access-context-manager perimeters dry-run enforce-all
gcloud access-context-manager perimeters dry-run enforce-all
```

Flags: `--etag`, `--policy`

### `list`

List the effective dry-run configuration across all Service Perimeters.

```bash
gcloud access-context-manager perimeters dry-run list
gcloud access-context-manager perimeters dry-run list
```

Flags: `--filter`, `--limit`, `--page-size`, `--policy`, `--sort-by`

### `update`  ⚠️ write

Update the dry-run mode configuration for a Service Perimeter.

```bash
gcloud access-context-manager perimeters dry-run update PERIMETER
gcloud access-context-manager perimeters dry-run update my-perimeter --add-resources="projects/123,projects/456" --remove-restricted-services="storage.googleapis.com" --add-access-levels="accessPolicies/123/accessLevels/a_level" --enable-vpc-accessible-services --clear-vpc-allowed-services
```

- `--add-resources`: Append the given values to the current Resources.
- `--remove-restricted-services`: Remove the given values from the current Restricted Services.
- `--add-access-levels`: Append the given values to the current Access Level.
- `--enable-vpc-accessible-services`: When specified restrict API calls within the Service Perimeter to the set of…
- `--clear-vpc-allowed-services`: Empty the current vpc allowed services.

Flags: `--async`, `--etag`, `--policy`, `--set-egress-policies`, `--set-ingress-policies`, `--set-vpc-accessible-services` (+11 more: `--help`)
