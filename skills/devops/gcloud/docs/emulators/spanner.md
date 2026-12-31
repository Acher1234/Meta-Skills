# `gcloud emulators spanner`

Manage your local Spanner emulator. Back to [index](index.md).

### `env-init`  ⚠️ write

Print the commands required to export Spanner emulator's env variables.

```bash
gcloud emulators spanner env-init
gcloud emulators spanner env-init
```

### `notices`  ⚠️ write

Print third-party notices for the local Cloud Spanner emulator.

```bash
gcloud emulators spanner notices
gcloud emulators spanner notices
```

Flags: `--use-docker`

### `start`  ⚠️ write

Start a local Cloud Spanner emulator.

```bash
gcloud emulators spanner start
gcloud emulators spanner start
```

Flags: `--enable-fault-injection`, `--host-port`, `--remote-functions-host-port`, `--rest-port`, `--use-docker`
