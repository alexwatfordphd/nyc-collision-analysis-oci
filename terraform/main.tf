# Specify intended version of Terraform and provider to use (OCI)
terraform {
  required_version = ">= 1.0"
  
  required_providers {
    oci = {
      source  = "oracle/oci"
      version = "~> 7.0"
    }
  }
}

# Configure the OCI Provider with relevant credentials
provider "oci" {
  region           = var.region
  tenancy_ocid     = var.tenancy_ocid
  user_ocid        = var.user_ocid
  fingerprint      = var.fingerprint
  private_key_path = var.private_key_path
}

# Create the Autonomous Database
resource "oci_database_autonomous_database" "collision_db" {
  # Required: Where to create it
  compartment_id = var.compartment_id
  
  # Required: Database identification
  db_name      = var.db_name      # Internal name: COLLISIONDB
  display_name = var.display_name # What you see in console: NYC Collisions Database
  
  # Required: Admin password
  admin_password = var.admin_password
  
  # Database configuration
  db_version   = "26ai"  # Oracle Database version (replace with 26ai if not working)
  db_workload  = "DW"   # Data Warehouse (good for analytics)
  
  # Free tier settings (IMPORTANT: keeps it free!)
  is_free_tier            = true
  license_model           = "LICENSE_INCLUDED"
  
  # Size settings (Always Free limits)
  data_storage_size_in_tbs = 1  # 1 TB storage (max for free tier)
  compute_count            = 1  # 1 OCPU (max for free tier)
  
  # Optional: Auto-scaling (disabled for free tier)
  is_auto_scaling_enabled = false
}