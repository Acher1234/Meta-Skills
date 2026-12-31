# `gcloud apphub applications`

Manage App Hub Applications. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to an Apphub application.

```bash
gcloud apphub applications add-iam-policy-binding APPLICATION --member --role
gcloud apphub applications add-iam-policy-binding my-app --location=us-east1 --role=roles/apphub.viewer --member=user:test-user@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The Cloud location for the application. To set the `location` attribute: *…

### `create`  ⚠️ write

Create an Apphub application.

```bash
gcloud apphub applications create APPLICATION --scope-type
gcloud apphub applications create my-app --location=us-east1 --scope-type=REGIONAL
```

- `--scope-type`: Scope of the Application. _SCOPE_TYPE_ must be one of: *GLOBAL*::: Represents…
- `--location`: The Cloud location for the application. To set the `location` attribute: *…

Flags: `--async`, `--business-owners`, `--criticality-type`, `--description`, `--developer-owners`, `--display-name`, `--environment-type`, `--operator-owners`

### `delete`  ⚠️ write

Delete an Apphub application.

```bash
gcloud apphub applications delete APPLICATION
gcloud apphub applications delete my-app --location=us-east1
```

- `--location`: The Cloud location for the application. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Describe an Apphub application.

```bash
gcloud apphub applications describe APPLICATION
gcloud apphub applications describe my-app --location=us-east1
```

- `--location`: The Cloud location for the application. To set the `location` attribute: *…

### `get-iam-policy`

Get the IAM policy for an Apphub application.

```bash
gcloud apphub applications get-iam-policy APPLICATION
gcloud apphub applications get-iam-policy my-app --location=us-east1
```

- `--location`: The Cloud location for the application. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Apphub applications.

```bash
gcloud apphub applications list --location
gcloud apphub applications list --location=us-east1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from an Apphub application.

```bash
gcloud apphub applications remove-iam-policy-binding APPLICATION --member --role
gcloud apphub applications remove-iam-policy-binding my-app --location=us-east1 --role=roles/apphub.viewer --member=user:test-user@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The Cloud location for the application. To set the `location` attribute: *…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for an Apphub application as defined in a JSON/YAML file.

```bash
gcloud apphub applications set-iam-policy APPLICATION POLICY_FILE
gcloud apphub applications set-iam-policy my-app --location=us-east1 /path/to/my_policy.json
gcloud apphub applications set-iam-policy my-app --location=us-east1 /path/to/my_policy.yaml
```

- `--location`: The Cloud location for the application. To set the `location` attribute: *…

### `update`  ⚠️ write

Update an Apphub application.

```bash
gcloud apphub applications update APPLICATION
gcloud apphub applications update my-app --location=us-east1 --environment-type=TEST
```

- `--location`: The Cloud location for the application. To set the `location` attribute: *…
- `--environment-type`: Environment Type of the application. _ENVIRONMENT_TYPE_ must be one of:…

Flags: `--async`, `--business-owners`, `--criticality-type`, `--description`, `--developer-owners`, `--display-name`, `--operator-owners`
