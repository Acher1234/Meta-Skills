# `gcloud artifacts generic`

Manage Artifact Registry generic artifacts. Back to [index](index.md).

### `download`  ⚠️ write

Download a generic artifact from a generic artifact repository.

```bash
gcloud artifacts generic download --destination --package --version
gcloud artifacts generic download --location=us-central1 --project=myproject --repository=myrepo             --package=mypackage --version=v0.1.0 --destination=/path/to/destination/             --name=myfile.txt
gcloud artifacts generic download --location=us-central1 --project=myproject --repository=myrepo             --package=mypackage --version=v0.1.0 --destination=/path/to/destination/             --name=myfile.txt --parallelism=4
```

- `--package`: The artifact to download.
- `--version`: The version of the artifact to download.
- `--destination`: The path where you want to save the downloaded file.
- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…

Flags: `--chunk-size`, `--name`, `--parallelism`

### `upload`  ⚠️ write

Uploads an artifact to a generic repository.

```bash
gcloud artifacts generic upload --package (--source \| --source-directory) --version
gcloud artifacts generic upload --location=us-central1 --project=myproject --repository=myrepo           --package=mypackage --version=v0.1.0 --source=/path/to/file/
gcloud artifacts generic upload --location=us-central1 --project=myproject --repository=myrepo           --package=mypackage --version=v0.1.0 --source=/path/to/file/ --destination-path=folder/file
```

- `--source-directory`: The directory you are uploading.
- `--package`: The package to upload.
- `--version`: The version of the package. You cannot overwrite an existing version in the…
- `--source`: The path to the file you are uploading.
- `--location`: Location of the repository. To set the `location` attribute: * provide the…

Flags: `--async`, `--destination-path`, `--repository`, `--skip-existing`
