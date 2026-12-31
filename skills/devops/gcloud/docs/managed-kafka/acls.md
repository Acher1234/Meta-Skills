# `gcloud managed-kafka acls`

Administer Managed Service for Apache Kafka acls. Back to [index](index.md).

### `add-acl-entry`  ⚠️ write

Add an acl entry to a Managed Service for Apache Kafka acl.

```bash
gcloud managed-kafka acls add-acl-entry ACL --operation --principal
gcloud managed-kafka acls add-acl-entry cluster --cluster=mycluster --location=us-central1 --principal='User:admin@project.iam.gserviceaccount.com' --operation=ALL --permission-type=ALLOW --host='*'
```

- `--principal`: The principal. Specified as Google Cloud account, with the Kafka…
- `--operation`: The operation type. Allowed values are: ALL, READ, WRITE, CREATE, DELETE,…
- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument `acl`…
- `--permission-type`: The permission type. Allowed values are: ALLOW, DENY.

Flags: `--host`

### `create`  ⚠️ write

Create a Managed Service for Apache Kafka acl.

```bash
gcloud managed-kafka acls create ACL (--acl-entries-from-file \| --acl-entry)
gcloud managed-kafka acls create cluster --cluster=mycluster --location=us-central1 --acl-entry=principal='User:admin@project.iam.gserviceaccount.com', operation=ALL,permission-type=ALLOW,host='*' --acl-entry=principal='User:reader@project.iam.gserviceaccount.com', operation=DESCRIBE,permission-type=ALLOW,host='*' --acl-entry=principal='User:reader@project.iam.gserviceaccount.com', operation=DESCRIBE_CONFIGS,permission-type=ALLOW,host='*'
```

- `--acl-entries-from-file`: Path to a JSON or YAML file containing the acl entries to use in the acl. Use…
- `--acl-entry`: An acl entry that configures access for a principal, for a specific operation…
- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument `acl`…

### `delete`  ⚠️ write

Delete a Managed Service for Apache Kafka ACL.

```bash
gcloud managed-kafka acls delete ACL
gcloud managed-kafka acls delete allTopics --cluster=mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument `acl`…

### `describe`

Describe a Managed Service for Apache Kafka acl.

```bash
gcloud managed-kafka acls describe ACL
gcloud managed-kafka acls describe consumerGroup/mygroup --cluster=mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument `acl`…

### `list`

List all Managed Service for Apache Kafka acls in a given cluster.

```bash
gcloud managed-kafka acls list CLUSTER
gcloud managed-kafka acls list mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-acl-entry`  ⚠️ write

Remove an acl entry from a Managed Service for Apache Kafka acl.

```bash
gcloud managed-kafka acls remove-acl-entry ACL --operation --principal
gcloud managed-kafka acls remove-acl-entry cluster --cluster=mycluster --location=us-central1 --principal='User:admin@project.iam.gserviceaccount.com' --operation=ALL --permission-type=ALLOW --host='*'
```

- `--principal`: The principal. Specified as Google Cloud account, with the Kafka…
- `--operation`: The operation type. Allowed values are: ALL, READ, WRITE, CREATE, DELETE,…
- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument `acl`…
- `--permission-type`: The permission type. Allowed values are: ALLOW, DENY.

Flags: `--host`

### `update`  ⚠️ write

Update a Managed Service for Apache Kafka acl.

```bash
gcloud managed-kafka acls update ACL (--acl-entries-from-file \| --acl-entry) --etag
gcloud managed-kafka acls update cluster --cluster=mycluster --location=us-central1 --acl-entry=principal='User:admin@project.iam.gserviceaccount.com',operation=ALL,permission-type=ALLOW,host='*' --etag=W/XYZ123
```

- `--acl-entries-from-file`: Path to a JSON or YAML file containing the acl entries to use in the acl. Use…
- `--acl-entry`: An acl entry that configures access for a principal, for a specific operation…
- `--etag`: etag returned in the response to a previous create or describe command. The…
- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument `acl`…
