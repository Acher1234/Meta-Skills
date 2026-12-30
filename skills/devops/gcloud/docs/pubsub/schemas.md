# `gcloud pubsub schemas`

Manage Pub/Sub schemas. Back to [index](index.md).

### `commit`  ⚠️ write

Commit a Pub/Sub schema revision.

```bash
gcloud pubsub schemas commit SCHEMA (--definition \| --definition-file) --type
gcloud pubsub schemas commit key-schema --definition="syntax = 'proto3'; message Message { optional string key = 1; }" --type=protocol-buffer To commit an equivalent AVRO schema revision, run:
gcloud pubsub schemas commit key-schema --definition="{ 'type': 'record', 'namespace': 'my.ns', 'name': 'KeyMsg', 'fields': [ { 'name': 'key', 'type': 'string' } ] }" --type=avro
```

- `--definition-file`: File containing the new schema definition. Use a full or relative path to a…
- `--definition`: The new definition of the schema.
- `--type`: The type of the schema.

### `create`  ⚠️ write

Create a Pub/Sub schema.

```bash
gcloud pubsub schemas create SCHEMA (--definition \| --definition-file) --type
gcloud pubsub schemas create key-schema --definition="syntax = 'proto3'; message Message { optional string key = 1; }" --type=PROTOCOL_BUFFER
gcloud pubsub schemas create key-schema --definition='{ "type": "record", "namespace": "my.ns", "name": "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }' --type=AVRO
```

- `--definition-file`: File containing schema definition. Use a full or relative path to a local file…
- `--definition`: Inline schema definition.
- `--type`: Type of the schema. _TYPE_ must be one of: *avro*, *protocol-buffer*.

### `delete`  ⚠️ write

Delete a Pub/Sub schema.

```bash
gcloud pubsub schemas delete SCHEMA
gcloud pubsub schemas delete my-schema
```

### `delete-revision`  ⚠️ write

Delete a Pub/Sub schema revision.

```bash
gcloud pubsub schemas delete-revision SCHEMA
gcloud pubsub schemas delete-revision key-schema@0a0b0c0d
```

### `describe`

Show details of a Pub/Sub schema.

```bash
gcloud pubsub schemas describe SCHEMA
gcloud pubsub schemas describe my-schema
```

### `list`

List Pub/Sub schemas.

```bash
gcloud pubsub schemas list
gcloud pubsub schemas list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`, `--view`

### `list-revisions`

List revisions of a Pub/Sub schema.

```bash
gcloud pubsub schemas list-revisions SCHEMA
gcloud pubsub schemas list-revisions my-schema
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`, `--view`

### `rollback`  ⚠️ write

Roll back a Pub/Sub schema to a specified revision.

```bash
gcloud pubsub schemas rollback SCHEMA --revision-id
gcloud pubsub schemas rollback key-schema --revision-id=0a0b0c0d
```

- `--revision-id`: The revision to roll back to.

### `validate-message`  ⚠️ write

Validate a message against a Pub/Sub schema.

```bash
gcloud pubsub schemas validate-message (--schema-name) --message --message-encoding
gcloud pubsub schemas validate-message --message="{\"key\": \"my-key\"}" --message-encoding=JSON --definition="syntax = 'proto3'; message Message { optional string key = 1; }" --type=PROTOCOL_BUFFER
gcloud pubsub schemas validate-message --definition='{ "type": "record", "namespace": "my.ns", "name": "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }' --type=AVRO
```

- `--schema-name`: Name or full path of an existing schema.
- `--message`: The message to validate against the schema.
- `--message-encoding`: The encoding of the message. _MESSAGE_ENCODING_ must be one of: *binary*,…
- `--definition`: Inline schema definition.
- `--type`: Type of the schema. _TYPE_ must be one of: *avro*, *protocol-buffer*.

Flags: `--definition-file`

### `validate-schema`  ⚠️ write

Validate a Pub/Sub schema.

```bash
gcloud pubsub schemas validate-schema (--definition \| --definition-file) --type
gcloud pubsub schemas validate-schema --definition="syntax = 'proto3'; message Message { optional string key = 1; }" --type=PROTOCOL_BUFFER
gcloud pubsub schemas validate-schema --definition='{ "type": "record", "namespace": "my.ns", "name": "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }' --type=AVRO
```

- `--definition-file`: File containing schema definition. Use a full or relative path to a local file…
- `--definition`: Inline schema definition.
- `--type`: Type of the schema. _TYPE_ must be one of: *avro*, *protocol-buffer*.
