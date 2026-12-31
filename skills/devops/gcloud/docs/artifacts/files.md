# `gcloud artifacts files`

Manage Artifact Registry files. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an Artifact Registry file.

```bash
gcloud artifacts files delete FILE
gcloud artifacts files delete pkg:v0.0.1:file1.txt
```

- `--location`: Location of the file. Overrides the default artifacts/location property value…

Flags: `--async`, `--repository`

### `describe`

Describe an Artifact Registry file.

```bash
gcloud artifacts files describe FILE
gcloud artifacts files describe my-file.txt
```

- `--location`: Location of the file. Overrides the default artifacts/location property value…

Flags: `--repository`

### `download`  ⚠️ write

Download an Artifact Registry file.

```bash
gcloud artifacts files download FILE --destination
gcloud artifacts files download --location=us-central1 --project=my-project --repository=my-repo --destination=~/ myfile
gcloud artifacts files download --location=us-central1 --project=my-project --repository=my-repo --destination=~/ --parallelism=4 myfile
```

- `--destination`: The path where you want to download the file.
- `--location`: Location of the file. To set the `location` attribute: * provide the argument…
- `--repository`: Repository of the file. To set the `repository` attribute: * provide the…
- `--parallelism`: Specifies the number of threads to use for downloading the file in parallel.

Flags: `--allow-overwrite`, `--local-filename`

### `list`

List Artifact Registry files.

```bash
gcloud artifacts files list
gcloud artifacts files list --repository=my-repo --location=us
gcloud artifacts files list --repository=my-repo --location=us --limit=5
```

- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--package`, `--page-size`, `--sort-by`, `--tag`, `--version`

### `update`  ⚠️ write

Update annotations on an Artifact Registry file.

```bash
gcloud artifacts files update FILE
gcloud artifacts files update my-file.txt --annotations=key1=value1,key2=value2
gcloud artifacts files update my-file.txt --annotations={}
```

- `--location`: Location of the file. Overrides the default artifacts/location property value…
- `--annotations`: List of annotations in the format of KEY=VALUE pairs to add, update, or…

Flags: `--repository`

### `upload`  ⚠️ write

Uploads files to Artifact Registry.

```bash
gcloud artifacts files upload (--source \| --source-directory)
gcloud artifacts files upload --location=us-central1           --project=myproject --repository=myrepo --file=myfile           --source=/path/to/file/
gcloud artifacts files upload --location=us-central1           --project=myproject --repository=myrepo --file=myfile           --source=/path/to/file/ --file-type=artifact
```

- `--source-directory`: The directory you are uploading.
- `--source`: The path to the file you are uploading.
- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--file`: The name under which the file will be uploaded. If not specified, the name of…

Flags: `--async`, `--file-type`, `--skip-existing`
