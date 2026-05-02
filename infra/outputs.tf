output "cluster_name" {
  description = "Generated name of the GKE cluster."
  value       = google_container_cluster.primary.name
}

output "cluster_location" {
  description = "Location of the GKE cluster."
  value       = google_container_cluster.primary.location
}

output "kubectl_get_credentials_command" {
  description = "Command for fetching cluster credentials."
  value       = "gcloud container clusters get-credentials ${google_container_cluster.primary.name} --region ${var.region} --project ${var.project_id}"
}

output "documents_bucket" {
  description = "Bucket used by the sample app for seeded documents."
  value       = google_storage_bucket.documents.name
}

output "workload_identity_service_account" {
  description = "GCP service account bound to the app workload identity."
  value       = google_service_account.app_workload.email
}

output "sample_app_namespace" {
  description = "Namespace hosting the sample application."
  value       = var.app_namespace
}

output "scenario_summary" {
  description = "Enabled insecure-by-design scenarios."
  value = {
    overprivileged_workload_identity = var.enable_overprivileged_workload_identity
    public_admin_service             = var.enable_public_admin_service
    weak_network_policy              = var.enable_weak_network_policy
    inline_secret_handling           = var.enable_inline_secret_handling
  }
}
