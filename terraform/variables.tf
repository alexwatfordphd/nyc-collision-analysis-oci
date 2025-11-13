# ============================================
# OCI Provider Configuration Variables
# ============================================

variable "region" {
  description = "OCI region where resources will be created"
  type        = string
}

variable "tenancy_ocid" {
  description = "OCID of your tenancy"
  type        = string
}

variable "user_ocid" {
  description = "OCID of your user"
  type        = string
}

variable "fingerprint" {
  description = "Fingerprint of your API key"
  type        = string
}

variable "private_key_path" {
  description = "Path to your private key file"
  type        = string
}

# ============================================
# Autonomous Database Configuration Variables
# ============================================

variable "compartment_id" {
  description = "OCID of the compartment where database will be created"
  type        = string
}

variable "admin_password" {
  description = "Admin password for the database (12-30 chars, mixed case, number, special char)"
  type        = string
  sensitive   = true
}

variable "db_name" {
  description = "Database name (letters and numbers only, max 14 chars)"
  type        = string
}

variable "display_name" {
  description = "Display name for the database"
  type        = string
}