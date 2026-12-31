# `gcloud edge-cache keysets`

Interact with and manage EdgeCacheKeyset resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an EdgeCacheKeyset resource.

```bash
gcloud edge-cache keysets create KEYSET
gcloud edge-cache keysets create my-keyset --public-key='id=KEYID,value=BASE64PUBLICKEY'
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--public-key`: Set of public keys to use for validating signed requests, when associated with…

Flags: `--async`, `--description`, `--labels`, `--validation-shared-key`

### `delete`  ⚠️ write

Delete an EdgeCacheKeyset resource.

```bash
gcloud edge-cache keysets delete KEYSET
gcloud edge-cache keysets delete my-keyset
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Show details about an EdgeCacheKeyset resource.

```bash
gcloud edge-cache keysets describe KEYSET
gcloud edge-cache keysets describe my-keyset
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export an EdgeCacheKeyset resource.

```bash
gcloud edge-cache keysets export KEYSET
gcloud edge-cache keysets export my-keyset --destination=keyset.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import an EdgeCacheKeyset resource.

```bash
gcloud edge-cache keysets import KEYSET
gcloud edge-cache keysets import my-keyset --source=my-keyset.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List EdgeCacheKeyset resources.

```bash
gcloud edge-cache keysets list
gcloud edge-cache keysets list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an EdgeCacheKeyset resource.

```bash
gcloud edge-cache keysets update KEYSET
gcloud edge-cache keysets update my-keyset --public-key='id=KEYID,value=BASE64PUBLICKEY'
gcloud edge-cache keysets update my-keyset --public-key='id=KEYID,value=BASE64PUBLICKEY' --public-key='id=EXISTING,value=EXISTINGPUBLICKEY'
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--public-key`: Set of public keys to use for validating signed requests, when associated with…

Flags: `--async`, `--description`, `--labels`, `--validation-shared-key`
