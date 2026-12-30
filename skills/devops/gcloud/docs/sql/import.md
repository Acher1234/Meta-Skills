# `gcloud sql import`

Provides commands to import Cloud SQL instances. Back to [index](index.md).

### `bak`  ⚠️ write

Import data into a Cloud SQL instance from a BAK file.

```bash
gcloud sql import bak INSTANCE [URI] --database
gcloud sql import bak my-instance gs://my-bucket/my-export.bak --database=my-database
gcloud sql import bak my-instance gs://my-bucket/my-export.bak --database=my-database --cert-path=gs://my-bucket/my-cert.crt --pvk-path=gs://my-bucket/my-key.key --prompt-for-pvk-password
```

- `--database`: A new database into which the import is made.
- `--cert-path`: Path to the encryption certificate file in Google Cloud Storage associated…
- `--pvk-path`: Path to the encryption private key file in Google Cloud Storage associated…
- `--prompt-for-pvk-password`: Prompt for the private key password associated with the BAK file with…

Flags: `--async`, `--bak-type`, `--keep-encrypted`, `--pvk-password`, `--recovery-only`, `--stop-at`, `--stop-at-mark`, `--striped` (+1 more: `--help`)

### `csv`  ⚠️ write

Imports data into a Cloud SQL instance from a CSV file.

```bash
gcloud sql import csv INSTANCE URI --database --table
```

- `--database`: The database (for example, guestbook) to which the import is made.
- `--table`: The database table to import csv file into.

Flags: `--async`, `--columns`, `--escape`, `--fields-terminated-by`, `--lines-terminated-by`, `--quote`, `--user`

### `sql`  ⚠️ write

Imports data into a Cloud SQL instance from a SQL dump file.

```bash
gcloud sql import sql INSTANCE URI
```

Flags: `--async`, `--clean`, `--database`, `--if-exists`, `--parallel`, `--threads`, `--user`

### `tde`  ⚠️ write

Import TDE certificate into a Cloud SQL for SQL Server instance.

```bash
gcloud sql import tde INSTANCE --cert-path --certificate (--prompt-for-pvk-password \| --pvk-password) --pvk-path
gcloud sql import tde my-instance --certificate=foo --cert-path=gs://my-bucket/my-cert.cert --pvk-path=gs://my-bucket/my-key.pvk --pvk-password=my-pvk-password
gcloud sql import tde my-instance --certificate=foo --cert-path=gs://my-bucket/my-cert.cert --pvk-path=gs://my-bucket/my-key.pvk --prompt-for-pvk-password
```

- `--certificate`: Name of the encryption certificate.
- `--cert-path`: Path to the encryption certificate file in Google Cloud Storage. The URI is in…
- `--pvk-path`: Path to the encryption private key file in Google Cloud Storage. The URI is in…
- `--pvk-password`: The private key password associated with the certificate file.
- `--prompt-for-pvk-password`: Prompt for the private key password associated with the certificate file with…

Flags: `--async`
