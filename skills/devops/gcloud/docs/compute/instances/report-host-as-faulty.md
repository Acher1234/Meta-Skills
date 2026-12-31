# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `report-host-as-faulty`  ⚠️ write

Report a host as faulty to start the repair process.

```bash
gcloud compute instances report-host-as-faulty INSTANCE_NAME --disruption-schedule --fault-reasons
gcloud compute instances report-host-as-faulty test-instance --fault-reasons=behavior=SILENT_DATA_CORRUPTION,description="affecting our ML job"           --disruption-schedule=IMMEDIATE
```

- `--fault-reasons`: Specified and can include one or more of the following types:…
- `--disruption-schedule`: Specifies the timing for initiating the fault reporting process. The default…
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

Flags: `--async`
