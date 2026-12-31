# `gcloud active-directory domains`

Manage Managed Microsoft AD domains. Back to [index](index.md).

### `create`  ⚠️ write

Create a Managed Microsoft AD domain.

```bash
gcloud active-directory domains create DOMAIN --region --reserved-ip-range
gcloud active-directory domains create my-domain.com --region=us-central1 --reserved-ip-range="10.172.0.0/24"
```

- `--region`: Google Compute Engine region in which to provision domain controllers.
- `--reserved-ip-range`: Classless Inter-Domain Routing range of internal addresses that are reserved…

Flags: `--admin-name`, `--async`, `--authorized-networks`, `--enable-audit-logs`, `--labels`

### `delete`  ⚠️ write

Delete a managed Microsoft Active Directory domain.

```bash
gcloud active-directory domains delete DOMAIN
gcloud active-directory domains delete my-domain.com
```

Flags: `--async`

### `describe`

Describe a Managed Microsoft AD domain.

```bash
gcloud active-directory domains describe DOMAIN
gcloud active-directory domains describe my-domain.com
```

### `describe-ldaps-settings`

Describe the LDAPS settings of a Managed Microsoft AD domain.

```bash
gcloud active-directory domains describe-ldaps-settings DOMAIN
gcloud active-directory domains describe-ldaps-settings my-domain.com
```

### `extend-schema`  ⚠️ write

Initiate schema extension for a Managed Microsoft AD domain.

```bash
gcloud active-directory domains extend-schema DOMAIN --description --ldif-file
gcloud active-directory domains extend-schema my-domain.com --description="Test Description" --ldif-file=demo.ldf --project=my-project --async
```

- `--description`: Description of schema change.
- `--ldif-file`: Local LDIF file path that contains commands for schema extension. The file…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `get-iam-policy`

Describe the IAM policy for a Managed Microsoft AD domain.

```bash
gcloud active-directory domains get-iam-policy DOMAIN
gcloud active-directory domains get-iam-policy my-domain.com
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Managed Microsoft AD domains.

```bash
gcloud active-directory domains list
gcloud active-directory domains list --limit=5
```

- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`

### `reset-admin-password`  ⚠️ write

Reset the admin password for a Managed Microsoft AD domain.

```bash
gcloud active-directory domains reset-admin-password DOMAIN
gcloud active-directory domains reset-admin-password my-domain.com
```

### `restore`  ⚠️ write

Restore a domain from the specified backup.

```bash
gcloud active-directory domains restore DOMAIN --backup
gcloud active-directory domains restore my-domain.com --backup=my-backup --async
```

- `--backup`: Name of the domain backup from which you want to restore the Managed Microsoft…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Managed Microsoft AD domain.

```bash
gcloud active-directory domains set-iam-policy DOMAIN POLICY_FILE
gcloud active-directory domains set-iam-policy my-domain.com policy.json
```

### `update`  ⚠️ write

Update a Managed Microsoft AD domain.

```bash
gcloud active-directory domains update DOMAIN
gcloud active-directory domains update my-domain.com --update-labels=env=test,service=foo \
gcloud active-directory domains update my-domain.com
```

- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--async`, `--enable-audit-logs` (+6 more: `--help`)

### `update-ldaps-settings`  ⚠️ write

Update the LDAPS settings for a domain.

```bash
gcloud active-directory domains update-ldaps-settings DOMAIN (--clear-certificates)
gcloud active-directory domains update-ldaps-settings my-domain.com --certificate-pfx-file=certificate-chain-with-private-key.pfx --certificate-password="password"
gcloud active-directory domains update-ldaps-settings my-domain.com --clear-certificates
```

- `--clear-certificates`: Disable LDAPS by deleting all existing certificates. Certificates will need to…
- `--certificate-pfx-file`: PKCS#12-formatted pfx file that specifies the certificate chain used to…
- `--certificate-password`: Password used to encrypt the PKCS#12 certificate. If not specified, command…

Flags: `--async`
