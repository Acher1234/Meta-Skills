# `gcloud container azure clients`

*(DEPRECATED)* Create and manage Azure clients. Back to [index](index.md).

### `create`  ⚠️ write

*(DEPRECATED)* Create an Azure client.

```bash
gcloud container azure clients create CLIENT --application-id --tenant-id
gcloud container azure clients create my-client --location=us-west1 --application-id=APP_ID --tenant-id=TENANT_ID
```

- `--application-id`: Azure Active Directory (AAD) Application/Client ID (GUID).
- `--tenant-id`: Azure Active Directory (AAD) tenant ID (GUID) to associate with the client.
- `--location`: Google Cloud location for the client. To set the `location` attribute: *…

Flags: `--async`, `--validate-only`

### `delete`  ⚠️ write

*(DEPRECATED)* Delete an Azure client.

```bash
gcloud container azure clients delete CLIENT
gcloud container azure clients delete my-client --location=us-west1
```

- `--location`: Google Cloud location for the client. To set the `location` attribute: *…

Flags: `--allow-missing`, `--async`

### `describe`

*(DEPRECATED)* Describe an Azure client.

```bash
gcloud container azure clients describe CLIENT
gcloud container azure clients describe my-client --location=us-west1
```

- `--location`: Google Cloud location for the client. To set the `location` attribute: *…

### `get-public-cert`

*(DEPRECATED)* Get the public certificate of an Azure client.

```bash
gcloud container azure clients get-public-cert CLIENT
gcloud container azure clients get-public-cert my-client --location=us-west1
gcloud container azure clients get-public-cert my-client --location=us-west1 --output-file=client.crt
```

- `--location`: Google Cloud location for the client. To set the `location` attribute: *…
- `--output-file`: Path to the output file to store PEM.

### `list`

*(DEPRECATED)* List Azure clients.

```bash
gcloud container azure clients list
gcloud container azure clients list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
