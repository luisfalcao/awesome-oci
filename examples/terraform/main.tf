terraform {
  required_providers {
    oci = {
      source = "oracle/oci"
    }
  }
}

provider "oci" {}

data "oci_identity_regions" "available" {}

output "regions" {
  value = data.oci_identity_regions.available.regions
}
