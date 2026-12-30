# `gcloud redis acl-policies revisions`

Manage ACL policies revisions of Memorystore for Redis Cluster instances. Back to [index](index.md).

### `describe`

Show metadata for a Memorystore for Redis Cluster ACL policy revision.

```bash
gcloud redis acl-policies revisions describe REVISION
gcloud redis acl-policies revisions describe my-acl-policy-revision --acl-policy=my-acl-policy --region=us-central1
```

- `--region`: The name of the Redis region of the revision. Overrides the default…
- `--acl-policy`: The ID of the ACL Policy. To set the `acl-policy` attribute: * provide the…

### `list`

List Redis ACL Policy Revisions.

```bash
gcloud redis acl-policies revisions list --acl-policy
gcloud redis acl-policies revisions list --acl-policy=my-acl-policy --region=us-central1
```

- `--acl-policy`: ID of the acl policy or fully qualified identifier for the acl policy. To set…
- `--region`: The name of the Redis region of the acl policy. Overrides the default…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
