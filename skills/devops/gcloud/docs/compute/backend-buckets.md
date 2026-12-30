# `gcloud compute backend-buckets`

Read and manipulate backend buckets. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Compute Engine backend bucket.

```bash
gcloud compute backend-buckets add-iam-policy-binding BACKEND_BUCKET --member --role
gcloud compute backend-buckets add-iam-policy-binding my-backend-bucket --region=REGION         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
gcloud compute backend-buckets add-iam-policy-binding my-backend-bucket --global         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser' $ gcloud compute backend-buckets add-iam-policy-binding my-backend-bucket         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Region of the backend bucket to operate on. Overrides the default…
- `--global`: If set, the backend bucket is global.

### `add-signed-url-key`  ⚠️ write

Add Cloud CDN Signed URL key to a backend bucket.

```bash
gcloud compute backend-buckets add-signed-url-key BACKEND_BUCKET_NAME --key-file --key-name
```

- `--key-file`: The file containing the RFC 4648 Section 5 base64url encoded 128-bit secret…
- `--key-name`: Name of the Cloud CDN Signed URL key.

### `create`  ⚠️ write

Create a backend bucket.

```bash
gcloud compute backend-buckets create BACKEND_BUCKET_NAME --gcs-bucket-name
```

- `--gcs-bucket-name`: The name of the Google Cloud Storage bucket to serve from. The storage bucket…
- `--region`: Region of the backend bucket to create. Overrides the default *compute/region*…

Flags: `--bypass-cache-on-request-headers`, `--cache-key-include-http-header`, `--cache-key-query-string-whitelist`, `--cache-mode`, `--client-ttl`, `--compression-mode`, `--custom-response-header`, `--default-ttl`, `--description`, `--enable-cdn`, `--global`, `--load-balancing-scheme`, `--max-ttl`, `--negative-caching`, `--negative-caching-policy`, `--request-coalescing`, `--resource-manager-tags`, `--serve-while-stale`, `--signed-url-cache-max-age`

### `delete`  ⚠️ write

Delete backend buckets.

```bash
gcloud compute backend-buckets delete BACKEND_BUCKET_NAME …
```

- `--region`: Region of the backend buckets to delete. Overrides the default…

Flags: `--global`

### `delete-signed-url-key`  ⚠️ write

Delete Cloud CDN Signed URL key from a backend bucket.

```bash
gcloud compute backend-buckets delete-signed-url-key BACKEND_BUCKET_NAME --key-name
```

- `--key-name`: Name of the Cloud CDN Signed URL key.

### `describe`

Describe a backend bucket.

```bash
gcloud compute backend-buckets describe BACKEND_BUCKET_NAME
```

- `--region`: Region of the backend bucket to describe. Overrides the default…

Flags: `--global`

### `get-iam-policy`

Get the IAM policy for a Compute Engine backend bucket.

```bash
gcloud compute backend-buckets get-iam-policy BACKEND_BUCKET
gcloud compute backend-buckets get-iam-policy my-backend-bucket --region=REGION
gcloud compute backend-buckets get-iam-policy my-backend-bucket --global
```

- `--region`: Region of the backend bucket to operate on. Overrides the default…
- `--global`: If set, the backend bucket is global.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Google Compute Engine backend buckets.

```bash
gcloud compute backend-buckets list [NAME …]
gcloud compute backend-buckets list
gcloud compute backend-buckets list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Compute Engine backend bucket.

```bash
gcloud compute backend-buckets remove-iam-policy-binding BACKEND_BUCKET --member --role
gcloud compute backend-buckets remove-iam-policy-binding my-backend-bucket --region=REGION         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
gcloud compute backend-buckets remove-iam-policy-binding my-backend-bucket --global         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser' $ gcloud compute backend-buckets remove-iam-policy-binding my-backend-bucket         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Region of the backend bucket to operate on. Overrides the default…
- `--global`: If set, the backend bucket is global.

### `set-iam-policy`  ⚠️ write

Set the IAM policy binding for a Compute Engine backend bucket.

```bash
gcloud compute backend-buckets set-iam-policy BACKEND_BUCKET POLICY_FILE
gcloud compute backend-buckets set-iam-policy my-backend-bucket policy.json --region=REGION
gcloud compute backend-buckets set-iam-policy my-backend-bucket policy.json --global
```

- `--region`: Region of the backend bucket to setIamPolicy. Overrides the default…
- `--global`: If set, the backend bucket is global.

### `test-iam-permissions`

Test IAM permissions for a Compute Engine backend bucket.

```bash
gcloud compute backend-buckets test-iam-permissions BACKEND_BUCKET --permissions
gcloud compute backend-buckets test-iam-permissions my-backend-bucket --permissions=compute.backendBuckets.get,compute.backendBuckets.update
gcloud compute backend-buckets test-iam-permissions my-backend-bucket --region=us-central1 --permissions=compute.regionBackendBuckets.get,compute.regionBackendBuckets.update
```

- `--permissions`: The set of permissions to check for the resource.
- `--region`: Region of the backend bucket to test IAM permissions for. Overrides the…

Flags: `--global`

### `update`  ⚠️ write

Update a backend bucket.

```bash
gcloud compute backend-buckets update BACKEND_BUCKET_NAME
```

- `--region`: Region of the backend bucket to update. Overrides the default *compute/region*…

Flags: `--bypass-cache-on-request-headers`, `--cache-key-include-http-header`, `--cache-key-query-string-whitelist`, `--cache-mode`, `--client-ttl`, `--compression-mode`, `--custom-response-header`, `--default-ttl`, `--description`, `--edge-security-policy`, `--enable-cdn`, `--gcs-bucket-name`, `--global`, `--max-ttl`, `--negative-caching`, `--negative-caching-policy`, `--request-coalescing`, `--serve-while-stale`, `--signed-url-cache-max-age` (+7 more: `--help`)
