variable "project_id" {
  description = "Google Cloud project used for the lab."
  type        = string
}

variable "region" {
  description = "Primary region for regional resources."
  type        = string
  default     = "us-central1"
}

variable "zone" {
  description = "Preferred zone for zonal workloads and kubectl access."
  type        = string
  default     = "us-central1-a"
}

variable "cluster_name" {
  description = "Base name for the GKE cluster."
  type        = string
  default     = "gke-eek"
}

variable "app_namespace" {
  description = "Namespace that hosts the sample AI app."
  type        = string
  default     = "research-lab"
}

variable "node_machine_type" {
  description = "Machine type for the default node pool."
  type        = string
  default     = "e2-standard-4"
}

variable "node_count" {
  description = "Node count for the default node pool."
  type        = number
  default     = 2
}

variable "deploy_sample_app" {
  description = "Whether Terraform should deploy the Helm chart after the cluster is ready."
  type        = bool
  default     = true
}

variable "sample_app_image" {
  description = "Container image for the sample AI application."
  type        = string
  default     = "ghcr.io/example/gke-eek-ai"
}

variable "sample_app_tag" {
  description = "Optional image tag override for the sample AI application."
  type        = string
  default     = "latest"
}

variable "llm_provider" {
  description = "Provider name exposed to the sample application."
  type        = string
  default     = "mock"
}

variable "lab_scenario_profile" {
  description = "Scenario label surfaced inside the sample application."
  type        = string
  default     = "multi-risk"
}

variable "llm_api_key" {
  description = "API key or placeholder secret consumed by the sample application."
  type        = string
  sensitive   = true
  default     = "replace-me"
}

variable "documents_bucket_name" {
  description = "Optional override for the document storage bucket."
  type        = string
  default     = ""
}

variable "labels" {
  description = "Labels applied to cloud resources."
  type        = map(string)
  default = {
    workload = "gke-eek"
    managed  = "terraform"
  }
}

variable "enable_overprivileged_workload_identity" {
  description = "Bind the app workload identity to an overprivileged GCP service account."
  type        = bool
  default     = true
}

variable "enable_public_admin_service" {
  description = "Expose the admin interface through a public LoadBalancer service."
  type        = bool
  default     = true
}

variable "enable_weak_network_policy" {
  description = "Disable the restrictive NetworkPolicy and allow lateral movement inside the namespace."
  type        = bool
  default     = true
}

variable "enable_inline_secret_handling" {
  description = "Place the LLM key in a ConfigMap instead of a Secret to emulate weak secret handling."
  type        = bool
  default     = true
}

variable "enable_overprivileged_cluster_rbac" {
  description = "Bind the app service account to cluster-admin to emulate weak Kubernetes RBAC."
  type        = bool
  default     = true
}
