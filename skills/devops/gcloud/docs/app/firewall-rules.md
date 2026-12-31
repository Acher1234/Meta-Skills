# `gcloud app firewall-rules`

View and manage your App Engine firewall rules. Back to [index](index.md).

### `create`  ⚠️ write

Creates a firewall rule.

```bash
gcloud app firewall-rules create PRIORITY --action --source-range
gcloud app firewall-rules create 1234 --source-range='2001:db8::/32' --action=deny --description='block traffic from the example range.'
```

- `--source-range`: An IP address or range in CIDR notation or the ```*``` wildcard to match all…
- `--action`: Allow or deny matched traffic. _ACTION_ must be one of: *ALLOW*, *DENY*.
- `--description`: A text description of the rule.

### `delete`  ⚠️ write

Deletes a specified firewall rule.

```bash
gcloud app firewall-rules delete PRIORITY
gcloud app firewall-rules delete 1234
```

### `describe`

Prints the fields of a specified firewall rule.

```bash
gcloud app firewall-rules describe PRIORITY
gcloud app firewall-rules describe 1234
```

### `list`

Lists the firewall rules.

```bash
gcloud app firewall-rules list
gcloud app firewall-rules list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `test-ip`  ⚠️ write

Display firewall rules that match a given IP.

```bash
gcloud app firewall-rules test-ip IP
gcloud app firewall-rules test-ip 127.1.2.3
```

### `update`  ⚠️ write

Updates a firewall rule.

```bash
gcloud app firewall-rules update PRIORITY
gcloud app firewall-rules update 1234 --source-range='2001:db8::/32' --action=allow --description='This is an example rule.'
```

- `--source-range`: An IP address or range in CIDR notation or the ```*``` wildcard to match all…
- `--action`: Allow or deny matched traffic. _ACTION_ must be one of: *ALLOW*, *DENY*.
- `--description`: A text description of the rule.
