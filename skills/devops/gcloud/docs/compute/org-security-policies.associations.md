# `gcloud compute org-security-policies associations`

Read and manipulate Compute Engine organization security policy associations. Back to [index](index.md).

### `create`  ⚠️ write

Create a new association between a security policy and an organization or folder resource.

```bash
gcloud compute org-security-policies associations create --security-policy
gcloud compute org-security-policies associations create --security-policy=123456789 --folder=987654321
```

- `--security-policy`: Unique numeric ID or short name of the organization security policy to…
- `--folder`: ID of the folder to associate the security policy with.

Flags: `--excluded-folders`, `--excluded-projects`, `--name`, `--organization`, `--project-number`, `--replace-association-on-target`

### `delete`  ⚠️ write

Delete a Compute Engine organization security policy association.

```bash
gcloud compute org-security-policies associations delete NAME --security-policy
gcloud compute org-security-policies associations delete example-association --security-policy=123456789
```

- `--security-policy`: Short name or numeric identifier of the organization security policy…

Flags: `--organization`

### `list`

List the associations of an organization or folder resource.

```bash
gcloud compute org-security-policies associations list (--folder \| --organization)
gcloud compute org-security-policies associations list --folder=987654321
```

- `--organization`: ID of the organization with which the association is listed.
- `--folder`: ID of the folder with which the association is listed.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
