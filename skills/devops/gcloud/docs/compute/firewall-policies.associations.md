# `gcloud compute firewall-policies associations`

Read and manipulate Compute Engine organization firewall policy associations. Back to [index](index.md).

### `create`  ⚠️ write

Create a new association between a firewall policy and an organization or folder resource.

```bash
gcloud compute firewall-policies associations create --firewall-policy
gcloud compute firewall-policies associations create --firewall-policy=123456789 --folder=987654321
```

- `--firewall-policy`: Unique security policy ID or short name of the hierarchical firewall policy to…
- `--folder`: ID of the folder with which the association is created.

Flags: `--name`, `--organization`, `--replace-association-on-target`

### `delete`  ⚠️ write

Delete a Compute Engine organization firewall policy association.

```bash
gcloud compute firewall-policies associations delete NAME --firewall-policy
gcloud compute firewall-policies associations delete example-association --firewall-policy=123456789
```

- `--firewall-policy`: Short name or numeric ID of the firewall policy that contains the association…

Flags: `--organization`

### `list`

List the associations of an organization or folder resource.

```bash
gcloud compute firewall-policies associations list (--folder \| --organization)
gcloud compute firewall-policies associations list --folder=987654321
```

- `--organization`: ID of the organization with which the association is listed.
- `--folder`: ID of the folder with which the association is listed.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
