# `gcloud firebase test ios`

*(DEPRECATED)* Command group for iOS application testing. Back to [index](index.md).

### `list-device-capacities`

*(DEPRECATED)* List capacity information for iOS models & versions.

```bash
gcloud firebase test ios list-device-capacities
gcloud firebase test ios list-device-capacities
gcloud firebase test ios list-device-capacities --filter=ipad
```

- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`

### `run`

*(DEPRECATED)* Invoke a test in Firebase Test Lab for iOS and view test results.

```bash
gcloud firebase test ios run [ARGSPEC]
gcloud firebase test ios run --test=XCTEST_ZIP --timeout=5m
gcloud firebase test ios run --test=XCTEST_ZIP --device=model=ipad5,version=11.2
```

- `--test`: The path to the test package (a zip file containing the iOS app and XCTest…
- `--timeout`: The max time this test execution can run before it is cancelled (default:…
- `--device`: A list of `DIMENSION=VALUE` pairs which specify a target device to test…

Flags: `--app`, `--async`, `--client-details`, `--filter`, `--limit`, `--num-flaky-test-attempts`, `--page-size`, `--record-video`, `--results-bucket`, `--results-dir`, `--results-history-name`, `--sort-by`, `--test-special-entitlements`, `--type`, `--xcode-version`, `--xctestrun-file`
