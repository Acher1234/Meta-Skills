# `gcloud privateca templates`

Manage certificate templates. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a certificate template.

```bash
gcloud privateca templates add-iam-policy-binding CERTIFICATE_TEMPLATE --member --role
gcloud privateca templates add-iam-policy-binding mtls-template --location='us-west1' --member='user:test-user@gmail.com' --role='roles/privateca.templateUser'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the Certificate Template. To set the `location` attribute: *…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a new certificate template.

```bash
gcloud privateca templates create CERTIFICATE_TEMPLATE --copy-sans --copy-subject
gcloud privateca templates create restricted-template --location=us-west1 --copy-subject --copy-sans --predefined-values-file=x509_parameters.yaml
gcloud privateca templates create dns-only-template --location=us-west1 --description="Restricts certificates to DNS SANs." --no-copy-subject --copy-sans --identity-cel-expression="subject_alt_names.all(san, san.type == DNS)"
```

- `--copy-subject`: If this is specified, the Subject from the certificate request will be copied…
- `--copy-sans`: If this is specified, the Subject Alternative Name extension from the…
- `--location`: The location of the CERTIFICATE_TEMPLATE. To set the `location` attribute: *…
- `--predefined-values-file`: A YAML file describing any predefined X.509 values set by this template. The…
- `--description`: A text description for the Certificate Template.

Flags: `--copy-all-requested-extensions`, `--copy-extensions-by-oid`, `--copy-known-extensions`, `--identity-cel-expression`, `--labels`, `--maximum-lifetime`

### `delete`  ⚠️ write

Delete a certificate template.

```bash
gcloud privateca templates delete CERTIFICATE_TEMPLATE
```

- `--location`: The location of the CERTIFICATE_TEMPLATE. To set the `location` attribute: *…

### `describe`

Show details about a certificate template.

```bash
gcloud privateca templates describe CERTIFICATE_TEMPLATE
gcloud privateca templates describe my-template --location=us-central1
```

- `--location`: The location of the Certificate Template. To set the `location` attribute: *…

### `get-iam-policy`

Get the IAM policy for a certificate template.

```bash
gcloud privateca templates get-iam-policy CERTIFICATE_TEMPLATE
gcloud privateca templates get-iam-policy mtls-template --location=us-west1
```

- `--location`: The location of the Certificate Template. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List certificate templates within a project.

```bash
gcloud privateca templates list
gcloud privateca templates list
gcloud privateca templates list --location=us-central1
```

- `--location`: The location you want to list the certificate templates for. Set this to "-"…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a certificate template.

```bash
gcloud privateca templates remove-iam-policy-binding CERTIFICATE_TEMPLATE --member --role
gcloud privateca templates remove-iam-policy-binding my-template --location=us-west1 --member='user:test-user@gmail.com' --role='roles/privateca.templateUser'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the Certificate Template. To set the `location` attribute: *…

Flags: `--all`, `--condition`, `--condition-from-file`

### `replicate`  ⚠️ write

Replicate a certificate template to multiple locations.

```bash
gcloud privateca templates replicate CERTIFICATE_TEMPLATE (--all-locations \| --target-locations)
gcloud privateca templates replicate my-template --location=us-west1 --all-locations
gcloud privateca templates replicate my-template --location=us-west1 --target-locations=us-west2,us-east1
```

- `--all-locations`: Replicate this template to all supported locations.
- `--target-locations`: Replicate this template to the given locations.
- `--location`: The location of the CERTIFICATE_TEMPLATE. To set the `location` attribute: *…

Flags: `--continue-on-error`, `--overwrite`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a certificate template.

```bash
gcloud privateca templates set-iam-policy CERTIFICATE_TEMPLATE POLICY_FILE
gcloud privateca templates set-iam-policy my-template --location=us-west1 policy.json
```

- `--location`: The location of the Certificate Template. To set the `location` attribute: *…

### `update`  ⚠️ write

Update a certificate template.

```bash
gcloud privateca templates update CERTIFICATE_TEMPLATE
gcloud privateca templates update dns-restricted --location=us-west1 --predefined-values-file=x509_parameters.yaml
gcloud privateca templates update dns-restricted --location=us-west1 --copy-subject
```

- `--location`: The location of the CERTIFICATE_TEMPLATE. To set the `location` attribute: *…
- `--predefined-values-file`: A YAML file describing any predefined X.509 values set by this template. The…
- `--copy-subject`: If this is specified, the Subject from the certificate request will be copied…

Flags: `--copy-all-requested-extensions`, `--copy-extensions-by-oid`, `--copy-known-extensions`, `--copy-sans`, `--description`, `--drop-known-extensions`, `--drop-oid-extensions`, `--identity-cel-expression` (+3 more: `--help`)
