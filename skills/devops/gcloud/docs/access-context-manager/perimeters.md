# `gcloud access-context-manager perimeters`

Manage Access Context Manager service perimeters. Back to [index](index.md).

### `create`  ⚠️ write

Create a new service perimeter.

```bash
gcloud access-context-manager perimeters create PERIMETER --title
gcloud access-context-manager perimeters create --title=my_perimeter_title --resources=projects/12345 --restricted-services="storage.googleapis.com" --policy=9876543
```

- `--title`: Short human-readable title for the service perimeter.
- `--resources`: Comma-separated list of resources (currently only projects, in the form…
- `--restricted-services`: Comma-separated list of services to which the perimeter boundary *does* apply…
- `--policy`: The ID of the access policy. To set the `policy` attribute: * provide the…

Flags: `--access-levels`, `--async`, `--description`, `--egress-policies`, `--enable-vpc-accessible-services`, `--ingress-policies`, `--perimeter-type`, `--vpc-accessible-services`, `--vpc-allowed-services`

### `delete`  ⚠️ write

Delete a service perimeter.

```bash
gcloud access-context-manager perimeters delete PERIMETER
```

Flags: `--async`, `--policy`

### `describe`

Show details about a service perimeter.

```bash
gcloud access-context-manager perimeters describe PERIMETER
```

Flags: `--policy`

### `list`

List service perimeters.

```bash
gcloud access-context-manager perimeters list
```

Flags: `--filter`, `--limit`, `--page-size`, `--policy`, `--sort-by`

### `replace-all`  ⚠️ write

Replace all existing service perimeters.

```bash
gcloud access-context-manager perimeters replace-all [POLICY] --source-file
```

- `--source-file`: Path to a file containing a list of service perimeters. An service perimeter…

Flags: `--etag`

### `update`  ⚠️ write

Update the enforced configuration for an existing Service Perimeter.

```bash
gcloud access-context-manager perimeters update PERIMETER
gcloud access-context-manager perimeters update my-perimeter --add-resources="projects/123,projects/456" --remove-restricted-services="storage.googleapis.com" --add-access-levels="accessPolicies/123/accessLevels/a_level" --enable-vpc-accessible-services --clear-vpc-allowed-services
```

- `--add-resources`: Append the given values to the current resources.
- `--remove-restricted-services`: Remove the given values from the current restricted services.
- `--add-access-levels`: Append the given values to the current access levels.
- `--enable-vpc-accessible-services`: When specified restrict API calls within the Service Perimeter to the set of…
- `--clear-vpc-allowed-services`: Empty the current vpc allowed services.

Flags: `--description`, `--etag`, `--policy`, `--set-access-levels`, `--set-egress-policies`, `--set-ingress-policies`, `--set-resources`, `--set-restricted-services`, `--set-vpc-accessible-services`, `--title`, `--type` (+11 more: `--help`)
