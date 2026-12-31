# `gcloud network-security org-address-groups`

Manage Network Security AddressGroups. Back to [index](index.md).

### `add-items`  ⚠️ write

Add items to an address group of organization.

```bash
gcloud network-security org-address-groups add-items ADDRESS_GROUP
gcloud network-security org-address-groups add-items my-address-group --items=192.168.1.1 --organization=1234
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--items`: Items to be added to the address group.
- `--organization`: Organization number. To set the `organization` attribute: * provide the…

Flags: `--async`

### `clone-items`  ⚠️ write

Clone items from source address group of organization.

```bash
gcloud network-security org-address-groups clone-items ADDRESS_GROUP
gcloud network-security org-address-groups clone-items my-address-group --organization=1234 --source=other-address-group
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--organization`: Organization number. To set the `organization` attribute: * provide the…
- `--source`: Source address group to be cloned from.

Flags: `--async`

### `create`  ⚠️ write

Create an address group.

```bash
gcloud network-security org-address-groups create ADDRESS_GROUP --capacity --type
gcloud network-security org-address-groups create my-address-group --type=IPV4 --capacity=100 --description="optional description" --organization=1234
```

- `--type`: Type of the address group. _TYPE_ must be one of: *ipv4*, *ipv6*.
- `--capacity`: Capacity of the address group.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--description`: Description of the address group.
- `--organization`: Organization number. To set the `organization` attribute: * provide the…

Flags: `--async`, `--items`, `--labels`, `--purpose`

### `delete`  ⚠️ write

Delete address group.

```bash
gcloud network-security org-address-groups delete ADDRESS_GROUP
gcloud network-security org-address-groups delete my-address-group --location=global --organization=1234
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--organization`: Organization number. To set the `organization` attribute: * provide the…

Flags: `--async`

### `describe`

Describe an address group.

```bash
gcloud network-security org-address-groups describe ADDRESS_GROUP
gcloud network-security org-address-groups describe my-address-group --organization=1234
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--organization`: Organization number. To set the `organization` attribute: * provide the…

### `list`

List address groups.

```bash
gcloud network-security org-address-groups list --location
gcloud network-security org-address-groups list --location=global --organization=1234
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: Organization number. To set the `organization` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-references`

Lists References of an Organization Address Group.

```bash
gcloud network-security org-address-groups list-references ADDRESS_GROUP
gcloud network-security org-address-groups list-references my-address-group
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `remove-items`  ⚠️ write

Remove items from an address group of organization.

```bash
gcloud network-security org-address-groups remove-items ADDRESS_GROUP
gcloud network-security org-address-groups remove-items my-address-group --items=192.168.1.1 --organization=1234
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--items`: Items to be removed from the address group.
- `--organization`: Organization number. To set the `organization` attribute: * provide the…

Flags: `--async`

### `update`  ⚠️ write

Update an address group.

```bash
gcloud network-security org-address-groups update ADDRESS_GROUP
gcloud network-security org-address-groups update my-address-group --description="New description" --organization=1234
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--description`: New description of the address group.
- `--organization`: Organization number. To set the `organization` attribute: * provide the…

Flags: `--async`, `--items`, `--purpose` (+3 more: `--help`)
