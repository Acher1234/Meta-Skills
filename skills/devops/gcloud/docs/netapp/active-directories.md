# `gcloud netapp active-directories`

Create and manage Cloud NetApp Active Directories. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Active Directory.

```bash
gcloud netapp active-directories create ACTIVE_DIRECTORY --dns --domain --net-bios-prefix --password --username
gcloud netapp active-directories create AD_NAME --location=us-central1 --domain=example-domain.com --dns=0.0.0.0 --net-bios-prefix=prefix-1 --enable-aes=true --username=user1 --password="secure1" --backup-operators=backup_op1,backup_op2 --security-operators=sec_op1,sec_op2 --enable-ldap-signing=false
```

- `--domain`: The Active Directory domain.
- `--dns`: A comma separated list of DNS server IP addresses for the Active Directory…
- `--net-bios-prefix`: NetBIOS prefix name of the server.
- `--username`: Username of the Active Directory domain administrator.
- `--password`: Password of the Active Directory domain administrator.

Flags: `--administrators`, `--async`, `--backup-operators`, `--description`, `--enable-aes`, `--enable-ldap-signing`, `--encrypt-dc-connections`, `--kdc-hostname`, `--kdc-ip`, `--labels`, `--location`, `--nfs-users-with-ldap`, `--organizational-unit`, `--security-operators`, `--site`

### `delete`  ⚠️ write

Delete a Cloud NetApp Active Directory.

```bash
gcloud netapp active-directories delete ACTIVE_DIRECTORY
gcloud netapp active-directories delete AD_NAME --location=us-central1
gcloud netapp active-directories delete AD_NAME --location=us-central1 --async
```

- `--location`: The location of the active_directory. To set the `location` attribute: *…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Show metadata for a Cloud NetApp Active Directory.

```bash
gcloud netapp active-directories describe ACTIVE_DIRECTORY
gcloud netapp active-directories describe AD_NAME --location=us-central1
```

- `--location`: The location of the active_directory. To set the `location` attribute: *…

### `list`

List Cloud NetApp Active Directories.

```bash
gcloud netapp active-directories list
gcloud netapp active-directories list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud NetApp Active Directory.

```bash
gcloud netapp active-directories update ACTIVE_DIRECTORY --dns --domain --net-bios-prefix --password --username
gcloud netapp active-directories update AD_NAME --location=us-central1 --domain=new-domain.com --dns=1.1.1.1 --site=new_site --net-bios-prefix=new_prefix --organizational-unit=ou2 --enable-aes=true --username=user2 --password="secure2" --backup-operators=backup_op1,backup_op2 --security-operators=secure_op1,secure_op2 --administrators=admin_op1,admin_op2 --enable-ldap-signing=true --encrypt-dc-connections=yes --kdc-hostname=kdc-host1
```

- `--domain`: The Active Directory domain.
- `--dns`: A comma separated list of DNS server IP addresses for the Active Directory…
- `--net-bios-prefix`: NetBIOS prefix name of the server.
- `--username`: Username of the Active Directory domain administrator.
- `--password`: Password of the Active Directory domain administrator.

Flags: `--administrators`, `--async`, `--backup-operators`, `--description`, `--enable-aes`, `--enable-ldap-signing`, `--encrypt-dc-connections`, `--kdc-hostname`, `--kdc-ip`, `--location`, `--nfs-users-with-ldap`, `--organizational-unit`, `--security-operators`, `--site` (+3 more: `--help`)
