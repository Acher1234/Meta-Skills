# `gcloud secrets`

Google Secret Manager allows users to store and retrieve secrets such as API keys, certificates, passwords on Google Cloud. Google Secret Manager is integrated with Cloud IAM and Cloud Audit Logging so users can manage permissions on individual secrets and monitor how these are used. To learn more about Google Secret Manager, visit: https://cloud.google.com/secret-manager/ To read API and usage…

23 GA commands. Open the file for the resource you need. Back to [groups](../groups.md). Preview features: `gcloud beta secrets …` / `gcloud alpha …`.

| File | Commands | What |
|---|---|---|
| [`(group commands)`](secrets.md) | add-iam-policy-binding, create, delete, describe, enable-managed-rotation, get-iam-policy, … | Manage secrets on Google Cloud. |
| [`locations`](locations.md) | describe, list | Manage locations of users' secrets. |
| [`replication`](replication.md) | get, set, update | Manage secret replication. |
| [`versions`](versions.md) | access, add, describe, destroy, disable, enable, … | Manage secret versions. |
