# `gcloud services peered-dns-domains`

Peered DNS domains for various private service connections. Back to [index](index.md).

### `create`  ⚠️ write

Create a peered DNS domain for a private service connection.

```bash
gcloud services peered-dns-domains create NAME --dns-suffix --network
gcloud services peered-dns-domains create example-com --network=my-network --service=peering-service --dns-suffix=example.com.
gcloud services peered-dns-domains create example-com --network=my-network --service=peering-service --dns-suffix=example.com. --async
```

- `--network`: The network in the consumer project peered with the service.
- `--dns-suffix`: The DNS domain name suffix of the peered DNS domain.
- `--service`: The name of the service to create a peered DNS domain for.
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `delete`  ⚠️ write

Delete a peered DNS domain for a private service connection.

```bash
gcloud services peered-dns-domains delete NAME --network
gcloud services peered-dns-domains delete example-com --network=my-network --service=peering-service
gcloud services peered-dns-domains delete example-com --network=my-network --service=peering-service --async
```

- `--network`: The network in the consumer project peered with the service.
- `--service`: The name of the service to delete a peered DNS domain for.
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `list`

List the peered DNS domains for a private service connection.

```bash
gcloud services peered-dns-domains list --network
gcloud services peered-dns-domains list --network=my-network --service=peering-service
```

- `--network`: Network in the consumer project peered with the service.
- `--service`: Name of the service to list the peered DNS domains for.
