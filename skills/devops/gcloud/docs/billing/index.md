# `gcloud billing`

Manage billing accounts and associate them with projects. ## EXAMPLES To list billing accounts associated with the current user, run: $ gcloud billing accounts list To link one of the billing accounts `0X0X0X-0X0X0X-0X0X0X` with a project `my-project`, run: $ gcloud billing projects link my-project --billing-account 0X0X0X-0X0X0X-0X0X0X

15 GA commands. Open the file for the resource you need. Back to [groups](../groups.md). Preview features: `gcloud beta billing …` / `gcloud alpha …`.

| File | Commands | What |
|---|---|---|
| [`accounts`](accounts.md) | add-iam-policy-binding, describe, get-iam-policy, list, remove-iam-policy-binding, set-iam-policy | Manage billing accounts. |
| [`budgets`](budgets.md) | create, delete, describe, list, update | Manage the budgets of your billing accounts. |
| [`projects`](projects.md) | describe, link, list, unlink | Manage the billing account configuration of your projects. |
