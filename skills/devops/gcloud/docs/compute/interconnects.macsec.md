# `gcloud compute interconnects macsec`

Read and manipulate Compute Engine interconnect MACsec configuration. Back to [index](index.md).

### `add-key`  ⚠️ write

Add pre-shared key to a Compute Engine interconnect MACsec configuration.

```bash
gcloud compute interconnects macsec add-key NAME --key-name
gcloud compute interconnects macsec add-key example-interconnect --key-name=default-key --start-time=2021-02-01T12:12:12Z
```

- `--key-name`: A name of pre-shared key being added to MACsec configuration of the…
- `--start-time`: A RFC3339 timestamp on or after which the key is valid. startTime can be in…

### `get-config`

Get MACsec configuration of a Compute Engine interconnect.

```bash
gcloud compute interconnects macsec get-config NAME
gcloud compute interconnects macsec get-config example-interconnect
```

### `remove-key`  ⚠️ write

Remove pre-shared key from a Compute Engine interconnect MACsec configuration.

```bash
gcloud compute interconnects macsec remove-key NAME --key-name
gcloud compute interconnects macsec remove-key example-interconnect --key-name=default-key
```

- `--key-name`: The name of pre-shared key being removed from MACsec configuration of the…

### `update`  ⚠️ write

Update a Compute Engine interconnect MACsec configuration.

```bash
gcloud compute interconnects macsec update NAME
gcloud compute interconnects macsec update example-interconnect --enabled
```

- `--enabled`: Enable or disable MACsec on this Interconnect. MACsec enablement will fail if…

Flags: `--fail-open`

### `update-key`  ⚠️ write

Update pre-shared key in a Compute Engine interconnect MACsec configuration.

```bash
gcloud compute interconnects macsec update-key NAME --key-name
gcloud compute interconnects macsec update-key example-interconnect --key-name=default-key --start-time=2021-02-01T12:12:12Z
```

- `--key-name`: A name of pre-shared key being added to MACsec configuration of the…
- `--start-time`: A RFC3339 timestamp on or after which the key is valid. startTime can be in…
