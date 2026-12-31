# `gcloud recaptcha firewall-policies`

Managed reCAPTCHA Firewall Policies. Back to [index](index.md).

### `create`  ⚠️ write

Create a Firewall Policy.

```bash
gcloud recaptcha firewall-policies create
gcloud recaptcha firewall-policies create --path='/login/*' --condition='recaptcha.assessment_type == AssessmentType.LITE
```

- `--path`: The path for which this policy applies, specified as a glob pattern. For more…
- `--condition`: A CEL (Common Expression Language) conditional expression that specifies if…

Flags: `--actions`, `--description`

### `delete`  ⚠️ write

Delete one or more reCAPTCHA Firewall Policies.

```bash
gcloud recaptcha firewall-policies delete FIREWALL_POLICY
gcloud recaptcha firewall-policies delete policy-id
```

### `describe`

Describe reCAPTCHA Firewall Policy.

```bash
gcloud recaptcha firewall-policies describe FIREWALL_POLICY
gcloud recaptcha firewall-policies describe policy-id
```

### `list`

List reCAPTCHA Firewall Policies.

```bash
gcloud recaptcha firewall-policies list
gcloud recaptcha firewall-policies list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `reorder`  ⚠️ write

Reorder all Firewall Policies.

```bash
gcloud recaptcha firewall-policies reorder --names
gcloud recaptcha firewall-policies reorder --names=policy-name,policy-name,policy-name
```

- `--names`: Names of all firewall policies in desired order.

### `update`  ⚠️ write

Update a Firewall Policy.

```bash
gcloud recaptcha firewall-policies update FIREWALL_POLICY
gcloud recaptcha firewall-policies update policy-id --description='updated description' --actions=block
```

- `--description`: A description of what this policy aims to achieve, for convenience purposes.…
- `--actions`: The actions that the caller should take regarding the user. There should be at…

Flags: `--condition`, `--path`
