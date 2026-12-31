# `gcloud agent-registry skill-encryption-spec`

Manage the Skill encryption spec of a location. Back to [index](index.md).

### `describe`

Describe the Skill encryption spec of a location.

```bash
gcloud agent-registry skill-encryption-spec describe --location
gcloud agent-registry skill-encryption-spec describe --location=us
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`

### `update`  ⚠️ write

Update the Skill encryption spec of a location.

```bash
gcloud agent-registry skill-encryption-spec update --kms-key --location
gcloud agent-registry skill-encryption-spec update --location=us --kms-key=projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-key
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--kms-key`: Resource name of the Cloud KMS key that is used to encrypt Skills in the…

Flags: `--async`, `--endpoint-mode`
