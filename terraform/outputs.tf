# Output the database name
output "database_name" {
  description = "The name of the Autonomous Database"
  value       = oci_database_autonomous_database.collision_db.db_name
}

# Output the database OCID (like a unique ID)
output "database_id" {
  description = "OCID of the Autonomous Database"
  value       = oci_database_autonomous_database.collision_db.id
}

# Output the connection strings (marked sensitive so they're hidden)
output "connection_strings" {
  description = "Connection strings for the database"
  value       = oci_database_autonomous_database.collision_db.connection_strings
  sensitive   = true
}

# Output the database state
output "database_state" {
  description = "Current state of the database"
  value       = oci_database_autonomous_database.collision_db.state
}

# Output when the database was created
output "time_created" {
  description = "Time the database was created"
  value       = oci_database_autonomous_database.collision_db.time_created
}