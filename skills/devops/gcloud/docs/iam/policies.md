# `gcloud iam policies`

Manage IAM deny policies. Back to [index](index.md).

### `create`  ⚠️ write

Create a policy on the given attachment point with the given name.

```bash
gcloud iam policies create POLICY_ID --attachment-point --kind --policy-file
gcloud iam policies create my-deny-policy --attachment-point=cloudresourcemanager.googleapis.com/projects/123 --kind=denypolicies --policy-file=policy.json
```

- `--attachment-point`: Resource to which the policy is attached. For valid formats, see…
- `--kind`: Policy type. Use `denypolicies` for deny policies.
- `--policy-file`: Path to the file that contains the policy, in JSON or YAML format. For valid…

### `delete`  ⚠️ write

Delete a policy on the given attachment point with the given name.

```bash
gcloud iam policies delete POLICY_ID --attachment-point --kind
gcloud iam policies delete my-deny-policy --attachment-point=cloudresourcemanager.googleapis.com/projects/123 --kind=denypolicies --etag=abc
```

- `--attachment-point`: Resource to which the policy is attached. For valid formats, see…
- `--kind`: Policy type. Use `denypolicies` for deny policies.
- `--etag`: Etag that identifies the version of the existing policy. It can be obtained by…

### `get`

Get a policy on the given attachment point with the given name.

```bash
gcloud iam policies get POLICY_ID --attachment-point --kind
gcloud iam policies get my-deny-policy --attachment-point=cloudresourcemanager.googleapis.com/projects/123 --kind=denypolicies
```

- `--attachment-point`: Resource to which the policy is attached. For valid formats, see…
- `--kind`: Policy type. Use `denypolicies` for deny policies.

### `list`

List the policies on the given attachment point.

```bash
gcloud iam policies list --attachment-point --kind
gcloud iam policies list --attachment-point=cloudresourcemanager.googleapis.com/projects/123 --kind=denypolicies
```

- `--attachment-point`: Resource to which the policy is attached. For valid formats, see…
- `--kind`: Policy type. Use `denypolicies` for deny policies.

Flags: `--filter`, `--limit`, `--page-size`, `--page-token`, `--sort-by`

### `update`  ⚠️ write

Update the policy on the given attachment point with the given name.

```bash
gcloud iam policies update POLICY_ID --attachment-point --kind --policy-file
gcloud iam policies update my-deny-policy --attachment-point=cloudresourcemanager.googleapis.com/projects/123 --kind=denypolicies --policy-file=policy.json --etag=abc
```

- `--attachment-point`: Resource to which the policy is attached. For valid formats, see…
- `--kind`: Policy type. Use `denypolicies` for deny policies.
- `--policy-file`: Path to the file that contains the policy, in JSON or YAML format. For valid…
- `--etag`: Etag that identifies the version of the existing policy. It can be obtained by…
