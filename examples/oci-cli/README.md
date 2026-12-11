# OCI CLI: read-only inventory

Configure the [OCI CLI](https://github.com/oracle/oci-cli) with an authorized profile. Commands below do not provision resources.

```bash
oci --version
oci iam region list
oci iam availability-domain list --compartment-id "$OCI_TENANCY_OCID"
```

Set OCI_TENANCY_OCID locally to your tenancy OCID; never commit configuration or keys. The profile needs appropriate read permissions. Consult the [CLI reference](https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/cliusing.htm).
