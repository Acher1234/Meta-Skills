# `gcloud recaptcha keys`

Managed reCAPTCHA Keys. Back to [index](index.md).

### `add-ip-override`  ⚠️ write

Add an IP override to a key.

```bash
gcloud recaptcha keys add-ip-override KEY --ip --override
gcloud recaptcha keys add-ip-override test-key --ip=1.2.3.4 --override=allow
```

- `--ip`: IP address to override for the key.
- `--override`: If set to allow, the IP address/CIDR range will be allowlisted for the key.…

### `create`  ⚠️ write

Create a Key.

```bash
gcloud recaptcha keys create --display-name
gcloud recaptcha keys create --display-name=test-key-name --web --allow-all-domains --integration-type=score
```

- `--display-name`: A human-readable name for the key. Typically a site or app name.
- `--web`: Creates a Key configured for websites.
- `--allow-all-domains`: If set, domain name enforcement will NOT be enabled on this key.
- `--integration-type`: Configures how reCAPTCHA will operate on your site. This only applies to 'web'…

Flags: `--action-score-thresholds`, `--allow-all-bundle-ids`, `--allow-all-package-names`, `--allow-amp-traffic`, `--android`, `--bundle-ids`, `--default-score-threshold`, `--domains`, `--express`, `--ios`, `--key-id`, `--labels`, `--package-names`, `--private-key-file`, `--security-preference`, `--support-non-google-app-store-distribution`, `--team-id`, `--testing-challenge`, `--testing-score`, `--universal` (+2 more: `--help`)

### `delete`  ⚠️ write

Delete one or more reCAPTCHA Keys.

```bash
gcloud recaptcha keys delete KEY
gcloud recaptcha keys delete test-key
```

### `describe`

Describe reCAPTCHA Key.

```bash
gcloud recaptcha keys describe KEY
gcloud recaptcha keys describe test-key
```

### `list`

List reCAPTCHA Keys.

```bash
gcloud recaptcha keys list
gcloud recaptcha keys list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-ip-overrides`

List IP overrides for a key.

```bash
gcloud recaptcha keys list-ip-overrides KEY
gcloud recaptcha keys list-ip-overrides test-key
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `migrate`  ⚠️ write

Migrate a key to reCAPTCHA Enterprise.

```bash
gcloud recaptcha keys migrate KEY
gcloud recaptcha keys migrate test-key
```

Flags: `--skip-billing-check`

### `remove-ip-override`  ⚠️ write

Remove an IP override from a key.

```bash
gcloud recaptcha keys remove-ip-override KEY --ip --override
gcloud recaptcha keys remove-ip-override test-key --ip=1.2.3.4 --override=allow
```

- `--ip`: IP address to override for the key.
- `--override`: If set to allow, the IP address/CIDR range will be removed from the…

### `update`  ⚠️ write

Update a Key.

```bash
gcloud recaptcha keys update KEY
gcloud recaptcha keys update test-key --labels="foo=bar" --web --domains=test.com.mx
```

- `--labels`: List of label KEY=VALUE pairs to add.
- `--web`: Configures the Key for websites.
- `--domains`: Domains or subdomains of websites allowed to use the key. All subdomains of an…

Flags: `--action-score-thresholds`, `--allow-all-bundle-ids`, `--allow-all-domains`, `--allow-all-package-names`, `--allow-amp-traffic`, `--android`, `--bundle-ids`, `--default-score-threshold`, `--display-name`, `--express`, `--ios`, `--key-id`, `--package-names`, `--private-key-file`, `--security-preference`, `--team-id`, `--universal`
