# `gcloud iam`

The gcloud iam command group lets you manage Google Cloud Identity & Access Management (IAM) service accounts and keys. Cloud IAM authorizes who can take action on specific resources, giving you full control and visibility to manage cloud resources centrally. For established enterprises with complex organizational structures, hundreds of workgroups and potentially many more projects, Cloud IAM…

164 GA commands. Open the file for the resource you need. Back to [groups](../groups.md). Preview features: `gcloud beta iam …` / `gcloud alpha …`.

| File | Commands | What |
|---|---|---|
| [`(group commands)`](iam.md) | list-grantable-roles, list-testable-permissions | Manage IAM service accounts and keys. |
| [`access-policies`](access-policies.md) | create, delete, describe, list, search-policy-bindings, update | Manage Access Policy resources. |
| [`oauth-clients`](oauth-clients.md) | create, delete, describe, list, undelete, update | Create and manage OAuth clients. |
| [`oauth-clients credentials`](oauth-clients.credentials.md) | create, delete, describe, list, update | Create and manage OAuth client credentials. |
| [`policies`](policies.md) | create, delete, get, list, update | Manage IAM deny policies. |
| [`policy-bindings`](policy-bindings.md) | create, delete, describe, list, search-target-policy-bindings, update | Manage PolicyBinding instances. |
| [`principal-access-boundary-policies`](principal-access-boundary-policies.md) | create, delete, describe, list, search-policy-bindings, update | Manage principal access boundary policies. |
| [`roles`](roles.md) | copy, create, delete, describe, list, undelete, … | Create and manipulate roles. |
| [`service-accounts`](service-accounts.md) | add-iam-policy-binding, create, delete, describe, disable, enable, … | Create and manipulate service accounts. |
| [`service-accounts keys`](service-accounts.keys.md) | create, delete, disable, enable, list, upload | Manage service account keys. |
| [`simulator`](simulator.md) | replay-recent-access | Understand how an IAM policy change could impact access before deploying the change. |
| [`workforce-pools`](workforce-pools.md) | create, create-cred-config, create-login-config, delete, describe, get-iam-policy, … | Create and manage workforce pools. |
| [`workforce-pools installed-apps`](workforce-pools.installed-apps.md) | create, delete, describe, list, undelete, update | Create and manage Workforce Pool Installed Apps. |
| [`workforce-pools operations`](workforce-pools.operations.md) | describe | Manage IAM workforce pool long-running operations. |
| [`workforce-pools providers`](workforce-pools.providers.md) | create-oidc, create-saml, delete, describe, list, undelete, … | Create and manage workforce pool providers. |
| [`workforce-pools providers keys`](workforce-pools.providers.keys.md) | create, delete, describe, list, undelete | Create and manage IAM workforce pool provider keys. |
| [`workforce-pools providers keys operations`](workforce-pools.providers.keys.operations.md) | describe | Manage IAM workforce pool provider key long-running operations. |
| [`workforce-pools providers operations`](workforce-pools.providers.operations.md) | describe | Manage IAM workforce pool provider long-running operations. |
| [`workforce-pools providers scim-tenants`](workforce-pools.providers.scim-tenants.md) | create, delete, describe, list, undelete, update | Manage IAM workforce identity pool provider SCIM tenants. |
| [`workforce-pools providers scim-tenants tokens`](workforce-pools.providers.scim-tenants.tokens.md) | create, delete, describe, list, update | Manage IAM workforce identity pool provider SCIM tenant tokens. |
| [`workforce-pools subjects`](workforce-pools.subjects.md) | delete, revoke-sessions, undelete | Create and manage workforce pool subjects. |
| [`workforce-pools subjects operations`](workforce-pools.subjects.operations.md) | describe | Manage IAM workforce pool subject long-running operations. |
| [`workload-identity-pools`](workload-identity-pools.md) | add-attestation-rule, add-iam-policy-binding, create, create-cred-config, delete, describe, … | Manage IAM workload identity pools. |
| [`workload-identity-pools managed-identities`](workload-identity-pools.managed-identities.md) | add-attestation-rule, create, delete, describe, list, list-attestation-rules, … | Manage IAM workload identity pool managed identities. |
| [`workload-identity-pools managed-identities operations`](workload-identity-pools.managed-identities.operations.md) | describe | Manage IAM workload identity pool managed identity long running operations. |
| [`workload-identity-pools namespaces`](workload-identity-pools.namespaces.md) | create, delete, describe, list, undelete, update | Manage IAM workload identity pool namespaces. |
| [`workload-identity-pools namespaces operations`](workload-identity-pools.namespaces.operations.md) | describe | Manage IAM workload identity pool namespace long running operations. |
| [`workload-identity-pools operations`](workload-identity-pools.operations.md) | describe | Manage IAM workload identity pool long running operations. |
| [`workload-identity-pools providers`](workload-identity-pools.providers.md) | create-aws, create-oidc, create-saml, create-x509, delete, describe, … | Manage IAM workload identity pool providers. |
| [`workload-identity-pools providers keys`](workload-identity-pools.providers.keys.md) | create, delete, describe, list, undelete | Manage IAM workload identity pool provider keys. |
| [`workload-identity-pools providers keys operations`](workload-identity-pools.providers.keys.operations.md) | describe | Manage IAM workload identity pool provider key long running operations. |
| [`workload-identity-pools providers operations`](workload-identity-pools.providers.operations.md) | describe | Manage IAM workload identity pool provider long running operations. |
