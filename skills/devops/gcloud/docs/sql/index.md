# `gcloud sql`

The gcloud sql command group lets you create and manage Google Cloud SQL databases. Cloud SQL is a fully-managed database service that makes it easy to set up, maintain, manage, and administer your relational databases in the cloud. More information on Cloud SQL can be found here: https://cloud.google.com/sql and detailed documentation can be found here: https://cloud.google.com/sql/docs/

87 GA commands. Open the file for the resource you need. Back to [groups](../groups.md). Preview features: `gcloud beta sql …` / `gcloud alpha …`.

| File | Commands | What |
|---|---|---|
| [`(group commands)`](sql.md) | connect, generate-login-token, reschedule-maintenance | Create and manage Google Cloud SQL databases. |
| [`backups`](backups.md) | create, delete, describe, list, patch, restore | Provide commands for working with backups of Cloud SQL instances. |
| [`blue-green-deployments`](blue-green-deployments.md) | create, delete, describe, list, switchover | Provide commands for managing Cloud SQL blue-green deployments. |
| [`databases`](databases.md) | create, delete, describe, list, patch | Provide commands for managing databases of Cloud SQL instances. |
| [`export`](export.md) | bak, csv, sql, tde | Provide commands to export Cloud SQL instances. |
| [`flags`](flags.md) | list | Provide a command to list flags. |
| [`import`](import.md) | bak, csv, sql, tde | Provides commands to import Cloud SQL instances. |
| [`instances`](instances.md) | acquire-ssrs-lease, clone, create, delete, describe, execute-sql, … | Provide commands for managing Cloud SQL instances. |
| [`operations`](operations.md) | cancel, describe, list, wait | Provide commands for working with Cloud SQL instance operations. |
| [`ssl client-certs`](ssl.client-certs.md) | create, delete, describe, list | Provide commands for managing client certificates of Cloud SQL instances. |
| [`ssl customer-managed-certs`](ssl.customer-managed-certs.md) | delete, list, update | Provide commands for managing customer managed certificates of Cloud SQL instances. |
| [`ssl entraid-certs`](ssl.entraid-certs.md) | create, list, rollback, rotate | Provide commands for managing Entra ID certificates of Cloud SQL instances. |
| [`ssl server-ca-certs`](ssl.server-ca-certs.md) | create, list, rollback, rotate | Provide commands for managing server CA certs of Cloud SQL instances. |
| [`ssl server-certs`](ssl.server-certs.md) | create, list, rollback, rotate | Provide commands for managing server certificates of Cloud SQL instances. |
| [`ssl-certs`](ssl-certs.md) | create, delete, describe, list | *(DEPRECATED)* Provide commands for managing SSL certificates of Cloud SQL instances. |
| [`tiers`](tiers.md) | list | Provide a command to list tiers. |
| [`users`](users.md) | assign-roles, create, delete, describe, list, set-password, … | Provide commands for managing Cloud SQL users. |
