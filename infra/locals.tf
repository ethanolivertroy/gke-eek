locals {
  suffix          = random_id.lab_suffix.hex
  cluster_name    = "${var.cluster_name}-${local.suffix}"
  bucket_name     = var.documents_bucket_name != "" ? var.documents_bucket_name : "${var.project_id}-${var.cluster_name}-${local.suffix}-docs"
  cluster_sa_name = "${var.cluster_name}-app-${local.suffix}"

  apis = toset([
    "artifactregistry.googleapis.com",
    "compute.googleapis.com",
    "container.googleapis.com",
    "iam.googleapis.com",
    "logging.googleapis.com",
    "monitoring.googleapis.com",
    "secretmanager.googleapis.com",
    "serviceusage.googleapis.com",
    "storage.googleapis.com",
  ])

  chart_values = {
    image = {
      repository = var.sample_app_image
      tag        = var.sample_app_tag
    }
    app = {
      namespace = var.app_namespace
      port      = 8000
      env = {
        GKE_EEK_ENVIRONMENT          = "lab"
        GKE_EEK_LLM_MODE             = var.llm_provider == "mock" ? "mock" : "hosted"
        GKE_EEK_APP_IDENTITY         = google_service_account.app_workload.email
        GKE_EEK_SERVICE_TIER         = "internal"
        GKE_EEK_LAB_SCENARIO_PROFILE = var.lab_scenario_profile
      }
    }
    serviceAccount = {
      annotations = var.enable_overprivileged_workload_identity ? {
        "iam.gke.io/gcp-service-account" = google_service_account.app_workload.email
      } : {}
    }
    scenarios = {
      overprivilegedWorkloadIdentity = {
        enabled           = var.enable_overprivileged_workload_identity
        gcpServiceAccount = google_service_account.app_workload.email
      }
      publicAdminService = {
        enabled = var.enable_public_admin_service
      }
      weakNetworkPolicy = {
        enabled = var.enable_weak_network_policy
      }
      inlineSecrets = {
        enabled = var.enable_inline_secret_handling
      }
      overprivilegedClusterRbac = {
        enabled = var.enable_overprivileged_cluster_rbac
      }
    }
    secrets = {
      llmApiKey = var.llm_api_key
    }
  }
}
