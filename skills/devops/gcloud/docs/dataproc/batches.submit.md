# `gcloud dataproc batches submit`

Submit a Dataproc batch job. Back to [index](index.md).

### `pyspark`  ⚠️ write

Submit a PySpark batch job.

```bash
gcloud dataproc batches submit pyspark MAIN_PYTHON_FILE JOB_ARG
gcloud dataproc batches submit pyspark my-pyspark.py --batch=my-batch --deps-bucket=gs://my-bucket --region=us-central1 --py-files='path/to/my/python/script.py'
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--batch`: The ID of the batch job to submit. The ID must contain only lowercase letters…
- `--deps-bucket`: A Cloud Storage bucket to upload workload dependencies.
- `--py-files`: Comma-separated list of Python scripts to be passed to the PySpark framework.…

Flags: `--archives`, `--async`, `--container-image`, `--files`, `--history-server-cluster`, `--jars`, `--kms-key`, `--labels`, `--metastore-service`, `--network`, `--properties`, `--request-id`, `--resource-manager-tag`, `--service-account`, `--staging-bucket`, `--subnet`, `--tags`, `--ttl`, `--user-workload-authentication-type`, `--version`

### `pyspark-notebook`  ⚠️ write

Submit a PySpark notebook batch job.

```bash
gcloud dataproc batches submit pyspark-notebook NOTEBOOK_FILE
gcloud dataproc batches submit pyspark-notebook my-pyspark-notebook.ipynb --batch=my-batch --deps-bucket=gs://my-bucket --region=us-central1 --param=input-path=gs://my-bucket/input --param=city=London --param=country=UK
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--batch`: The ID of the batch job to submit. The ID must contain only lowercase letters…
- `--deps-bucket`: A Cloud Storage bucket to upload workload dependencies.
- `--param`: Parameters to pass to the notebook for parameterization (papermill). This flag…

Flags: `--archives`, `--async`, `--container-image`, `--files`, `--history-server-cluster`, `--jars`, `--kms-key`, `--labels`, `--metastore-service`, `--network`, `--properties`, `--py-files`, `--request-id`, `--resource-manager-tag`, `--service-account`, `--staging-bucket`, `--subnet`, `--tags`, `--ttl`, `--user-workload-authentication-type` (+1 more: `--help`)

### `spark`  ⚠️ write

Submit a Spark batch job.

```bash
gcloud dataproc batches submit spark JOB_ARG (--class \| --jar)
gcloud dataproc batches submit spark --region=us-central1 --jar=my_jar.jar --deps-bucket=gs://my-bucket -- ARG1 ARG2
gcloud dataproc batches submit spark --region=us-central1 --class=org.my.main.Class --jars=my_jar1.jar,my_jar2.jar --deps-bucket=gs://my-bucket -- ARG1 ARG2
```

- `--jar`: URI of the main jar file.
- `--class`: Class contains the main method of the job. The jar file that contains the…
- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--deps-bucket`: A Cloud Storage bucket to upload workload dependencies.
- `--jars`: Comma-separated list of jar files to be provided to the classpaths.

Flags: `--archives`, `--async`, `--batch`, `--container-image`, `--files`, `--history-server-cluster`, `--kms-key`, `--labels`, `--metastore-service`, `--network`, `--properties`, `--request-id`, `--resource-manager-tag`, `--service-account`, `--staging-bucket`, `--subnet`, `--tags`, `--ttl`, `--user-workload-authentication-type`, `--version`

### `spark-r`  ⚠️ write

Submit a Spark R batch job.

```bash
gcloud dataproc batches submit spark-r MAIN_R_FILE JOB_ARG
gcloud dataproc batches submit spark-r my-main-r.r --deps-bucket=gs://my-bucket --region='us-central1' -- ARG1 ARG2
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--deps-bucket`: A Cloud Storage bucket to upload workload dependencies.

Flags: `--archives`, `--async`, `--batch`, `--container-image`, `--files`, `--history-server-cluster`, `--kms-key`, `--labels`, `--metastore-service`, `--network`, `--properties`, `--request-id`, `--resource-manager-tag`, `--service-account`, `--staging-bucket`, `--subnet`, `--tags`, `--ttl`, `--user-workload-authentication-type`, `--version`

### `spark-sql`  ⚠️ write

Submit a Spark SQL batch job.

```bash
gcloud dataproc batches submit spark-sql SQL_SCRIPT
gcloud dataproc batches submit spark-sql my-sql-script.sql --deps-bucket=gs://my-bucket --region=us-central1 --vars="NAME=VALUE,NAME2=VALUE2"
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--deps-bucket`: A Cloud Storage bucket to upload workload dependencies.
- `--vars`: Mapping of query variable names to values (equivalent to the Spark SQL…

Flags: `--async`, `--batch`, `--container-image`, `--history-server-cluster`, `--jars`, `--kms-key`, `--labels`, `--metastore-service`, `--network`, `--properties`, `--request-id`, `--resource-manager-tag`, `--service-account`, `--staging-bucket`, `--subnet`, `--tags`, `--ttl`, `--user-workload-authentication-type`, `--version`
