# `gcloud redis acl-policies`

Manage ACL policies of Memorystore for Redis Cluster instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a Redis ACL Policy.

```bash
gcloud redis acl-policies create ACL_POLICY --rules
gcloud redis acl-policies create my-acl-policy --region=us-east1 --rules="username=user1,rule='on ~keys:* +get'" --rules="username=user2,rule='off ~* -@all'"
```

- `--rules`: Required, The ACL rules within the ACL policy. Specify this flag multiple…
- `--region`: The name of the Redis region of the acl policy. Overrides the default…

Flags: `--request-id`

### `delete`  ⚠️ write

Delete a Redis ACL Policy.

```bash
gcloud redis acl-policies delete ACL_POLICY
gcloud redis acl-policies delete my-acl-policy --region=us-central1
```

- `--region`: The name of the Redis region of the acl policy. Overrides the default…

Flags: `--async`

### `describe`

Show metadata for a Memorystore for Redis Cluster ACL policy.

```bash
gcloud redis acl-policies describe ACL_POLICY
gcloud redis acl-policies describe my-acl-policy --region=us-central1
```

- `--region`: The name of the Redis region of the acl policy. Overrides the default…

### `list`

List Redis ACL Policies.

```bash
gcloud redis acl-policies list
gcloud alpha redis acl-policies list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update aclPolicies.

```bash
gcloud redis acl-policies update ACL_POLICY
gcloud redis acl-policies update
```

- `--region`: The name of the Redis region of the acl policy. Overrides the default…

Flags: `--async`, `--request-id`, `--rules` (+3 more: `--help`)
