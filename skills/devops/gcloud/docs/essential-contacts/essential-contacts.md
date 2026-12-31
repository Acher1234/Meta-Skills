# `gcloud essential-contacts`

Manage Essential Contacts. Back to [index](index.md).

### `compute`

Compute the essential contacts that are subscribed to the specified notification categories for a resource.

```bash
gcloud essential-contacts compute --notification-categories
```

- `--notification-categories`: list of notification categories contact is subscribed to.…

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--project`, `--sort-by`

### `create`  ⚠️ write

Create an essential contact.

```bash
gcloud essential-contacts create --email --language --notification-categories
```

- `--email`: email address of contact.
- `--language`: preferred language of contact. Must be a valid ISO 639-1 language code.
- `--notification-categories`: list of notification categories contact is subscribed to.…

Flags: `--folder`, `--organization`, `--project`

### `delete`  ⚠️ write

Delete an essential contact.

```bash
gcloud essential-contacts delete CONTACT_ID
```

Flags: `--folder`, `--organization`, `--project`

### `describe`

Describe an essential contact.

```bash
gcloud essential-contacts describe CONTACT_ID
```

Flags: `--folder`, `--organization`, `--project`

### `list`

List essential contacts for a resource.

```bash
gcloud essential-contacts list
```

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--project`, `--sort-by`

### `update`  ⚠️ write

Update an essential contact.

```bash
gcloud essential-contacts update CONTACT_ID
```

Flags: `--folder`, `--language`, `--notification-categories`, `--organization`, `--project`
