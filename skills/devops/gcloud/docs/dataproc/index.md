# `gcloud dataproc`

The gcloud dataproc command group lets you create and manage Dataproc clusters and jobs. Dataproc is an Apache Hadoop, Apache Spark, Apache Pig, and Apache Hive service. It easily processes big datasets at low cost, creating managed clusters of any size that scale down once processing is complete. More information on Dataproc can be found here: https://cloud.google.com/dataproc and detailed…

80 GA commands. Open the file for the resource you need. Back to [groups](../groups.md). Preview features: `gcloud beta dataproc …` / `gcloud alpha …`.

| File | Commands | What |
|---|---|---|
| [`autoscaling-policies`](autoscaling-policies.md) | delete, describe, export, get-iam-policy, import, list, … | Create and manage Dataproc autoscaling policies. |
| [`batches`](batches.md) | cancel, delete, describe, list, wait | Submit Dataproc batch jobs. |
| [`batches submit`](batches.submit.md) | pyspark, pyspark-notebook, spark, spark-r, spark-sql | Submit a Dataproc batch job. |
| [`clusters`](clusters.md) | create, delete, describe, diagnose, export, get-iam-policy, … | Create and manage Dataproc clusters. |
| [`clusters gke`](clusters.gke.md) | create | Create Dataproc GKE-based virtual clusters. |
| [`jobs`](jobs.md) | delete, describe, get-iam-policy, kill, list, set-iam-policy, … | Submit and manage Dataproc jobs. |
| [`jobs submit`](jobs.submit.md) | flink, hadoop, hive, pig, presto, pyspark, … | Submit Dataproc jobs to execute on a cluster. |
| [`node-groups`](node-groups.md) | describe, resize | Manage Dataproc node groups. |
| [`operations`](operations.md) | cancel, delete, describe, get-iam-policy, list, set-iam-policy | View and manage Dataproc operations. |
| [`workflow-templates`](workflow-templates.md) | create, delete, describe, export, get-iam-policy, import, … | Create and manage Dataproc workflow templates. |
| [`workflow-templates add-job`](workflow-templates.add-job.md) | hadoop, hive, pig, presto, pyspark, spark, … | Add Dataproc jobs to workflow template. |
