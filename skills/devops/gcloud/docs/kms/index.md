# `gcloud kms`

The gcloud kms command group lets you generate, use, rotate and destroy Google Cloud KMS keys. Cloud KMS is a cloud-hosted key management service that lets you manage encryption for your cloud services the same way you do on-premises. You can generate, use, rotate and destroy AES256 encryption keys. Cloud KMS is integrated with IAM and Cloud Audit Logging so that you can manage permissions on…

86 GA commands. Open the file for the resource you need. Back to [groups](../groups.md). Preview features: `gcloud beta kms …` / `gcloud alpha …`.

| File | Commands | What |
|---|---|---|
| [`(group commands)`](kms.md) | asymmetric-decrypt, asymmetric-sign, decapsulate, decrypt, encrypt, mac-sign, … | Manage cryptographic keys in the cloud. |
| [`autokey-config`](autokey-config.md) | describe, show-effective-config, update | Update and retrieve the AutokeyConfig. |
| [`ekm-config`](ekm-config.md) | add-iam-policy-binding, describe, get-iam-policy, remove-iam-policy-binding, set-iam-policy, update | Update and retrieve the EkmConfig. |
| [`ekm-connections`](ekm-connections.md) | add-iam-policy-binding, create, describe, get-iam-policy, list, remove-iam-policy-binding, … | Create and manage ekm connections. |
| [`import-jobs`](import-jobs.md) | add-iam-policy-binding, create, describe, get-iam-policy, list, remove-iam-policy-binding, … | Create and manage import jobs. |
| [`inventory`](inventory.md) | get-protected-resources-summary, list-keys, search-protected-resources | Manages the KMS Inventory and Key Tracking commands. |
| [`key-handles`](key-handles.md) | create, describe, list | Create and manage KeyHandle resources. |
| [`keyrings`](keyrings.md) | add-iam-policy-binding, create, delete, describe, get-iam-policy, list, … | Create and manage keyrings. |
| [`keys`](keys.md) | add-iam-policy-binding, create, delete, describe, get-iam-policy, list, … | Create and manage keys. |
| [`keys versions`](keys.versions.md) | create, delete, describe, destroy, disable, enable, … | Create and manage versions. |
| [`locations`](locations.md) | list | View locations available for a project. |
| [`operations`](operations.md) | describe | Commands for managing operations. |
| [`retired-resources`](retired-resources.md) | describe, list | Manage retired resources. |
| [`single-tenant-hsm`](single-tenant-hsm.md) | create, describe, list | Commands for managing single tenant HSM instances. |
| [`single-tenant-hsm proposal`](single-tenant-hsm.proposal.md) | approve, create, delete, describe, execute, list | Commands for managing single tenant HSM instance proposals. |
