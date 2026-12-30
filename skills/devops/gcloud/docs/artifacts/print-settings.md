# `gcloud artifacts print-settings`

Print snippets to add to native tools settings files. Back to [index](index.md).

### `gradle`  ⚠️ write

Print a snippet to add a repository to the Gradle build.gradle file.

```bash
gcloud artifacts print-settings gradle
gcloud artifacts print-settings gradle
gcloud artifacts print-settings gradle --repository="my-repository"
```

- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…

Flags: `--json-key`

### `mvn`  ⚠️ write

Print a snippet to add a Maven repository to the pom.xml file.

```bash
gcloud artifacts print-settings mvn
gcloud artifacts print-settings mvn
gcloud artifacts print-settings mvn --repository="my-repository"
```

- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…

Flags: `--json-key`

### `npm`  ⚠️ write

Print credential settings to add to the .npmrc file.

```bash
gcloud artifacts print-settings npm
gcloud artifacts print-settings npm
gcloud artifacts print-settings npm --repository="my-repository"
```

- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…

Flags: `--json-key`, `--scope`

### `python`  ⚠️ write

Print credential settings to add to the .pypirc and pip.conf files.

```bash
gcloud artifacts print-settings python
gcloud artifacts print-settings python
gcloud artifacts print-settings python --repository="my-repository"
```

- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…

Flags: `--json-key`
