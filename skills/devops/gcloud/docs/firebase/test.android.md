# `gcloud firebase test android`

*(DEPRECATED)* Command group for Android application testing. Back to [index](index.md).

### `list-device-capacities`

*(DEPRECATED)* List capacity information for Android models & versions.

```bash
gcloud firebase test android list-device-capacities
gcloud firebase test android list-device-capacities
gcloud firebase test android list-device-capacities --filter=redfin
```

- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`

### `run`

*(DEPRECATED)* Invoke a test in Firebase Test Lab for Android and view test results.

```bash
gcloud firebase test android run [ARGSPEC]
gcloud firebase test android run --app=APP_APK --timeout=100s
gcloud firebase test android run --app=APP_APK --device=model=NexusLowRes,orientation=landscape
```

- `--app`: The path to the application binary file. The path may be in the local…
- `--timeout`: The max time this test execution can run before it is cancelled (default:…
- `--device`: A list of `DIMENSION=VALUE` pairs which specify a target device to test…

Flags: `--additional-apks`, `--app-package`, `--async`, `--auto-google-login`, `--client-details`, `--device-ids`, `--directories-to-pull`, `--environment-variables`, `--filter`, `--limit`, `--locales`, `--network-profile`, `--num-flaky-test-attempts`, `--obb-files`, `--orientations`, `--os-version-ids`, `--other-files`, `--page-size`, `--performance-metrics`, `--record-video` (+15 more: `--help`)
