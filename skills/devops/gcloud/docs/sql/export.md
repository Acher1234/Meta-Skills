# `gcloud sql export`

Provide commands to export Cloud SQL instances. Back to [index](index.md).

### `bak`  ⚠️ write

Export data from a Cloud SQL instance to a BAK file.

```bash
gcloud sql export bak INSTANCE URI
gcloud sql export bak my-instance gs://my-bucket/my-export.bak --database=my-database
```

- `--database`: Database from which the export is made. Information on requirements can be…

Flags: `--async`, `--bak-type`, `--differential-base`, `--export-log-end-time`, `--export-log-start-time`, `--stripe-count`, `--striped`

### `csv`  ⚠️ write

Exports data from a Cloud SQL instance to a CSV file.

```bash
gcloud sql export csv INSTANCE URI --query
```

- `--query`: A SQL SELECT query (e.g., SELECT * FROM table) that specifies the data to…

Flags: `--async`, `--database`, `--escape`, `--fields-terminated-by`, `--lines-terminated-by`, `--offload`, `--quote`

### `sql`  ⚠️ write

Exports data from a Cloud SQL instance to a SQL file.

```bash
gcloud sql export sql INSTANCE URI
```

Flags: `--async`, `--clean`, `--database`, `--if-exists`, `--offload`, `--parallel`, `--table`, `--threads`

### `tde`  ⚠️ write

Export a TDE certificate from a Cloud SQL for SQL Server instance.

```bash
gcloud sql export tde INSTANCE --cert-path --certificate (--prompt-for-pvk-password \| --pvk-password) --pvk-path
gcloud sql export tde my-instance --certificate=foo --cert-path=gs://my-bucket/my-cert.cert --pvk-path=gs://my-bucket/my-key.pvk --pvk-password=my-pvk-password
gcloud sql export tde my-instance --certificate=foo --cert-path=gs://my-bucket/my-cert.cert --pvk-path=gs://my-bucket/my-key.pvk --prompt-for-pvk-password
```

- `--certificate`: Name of the encryption certificate.
- `--cert-path`: Path to the encryption certificate file in Google Cloud Storage. The URI is in…
- `--pvk-path`: Path to the encryption private key file in Google Cloud Storage. The URI is in…
- `--pvk-password`: The private key password associated with the certificate file.
- `--prompt-for-pvk-password`: Prompt for the private key password associated with the certificate file with…

Flags: `--async`
