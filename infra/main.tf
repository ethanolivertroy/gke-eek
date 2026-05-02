provider "google" {
  project = var.project_id
  region  = var.region
  zone    = var.zone
}

resource "random_id" "lab_suffix" {
  byte_length = 2
}

resource "google_project_service" "apis" {
  for_each                   = local.apis
  project                    = var.project_id
  service                    = each.value
  disable_on_destroy         = false
  disable_dependent_services = false
}

resource "google_compute_network" "lab" {
  name                    = "${local.cluster_name}-vpc"
  auto_create_subnetworks = false
  project                 = var.project_id

  depends_on = [google_project_service.apis]
}

resource "google_compute_subnetwork" "lab" {
  name          = "${local.cluster_name}-subnet"
  ip_cidr_range = "10.42.0.0/20"
  region        = var.region
  project       = var.project_id
  network       = google_compute_network.lab.id

  secondary_ip_range {
    range_name    = "pods"
    ip_cidr_range = "10.52.0.0/16"
  }

  secondary_ip_range {
    range_name    = "services"
    ip_cidr_range = "10.62.0.0/20"
  }
}

resource "google_service_account" "app_workload" {
  account_id   = substr(replace(local.cluster_sa_name, "-", ""), 0, 28)
  display_name = "gke-eek sample AI workload"
  project      = var.project_id
}

resource "google_project_iam_member" "app_bucket_object_admin" {
  count   = var.enable_overprivileged_workload_identity ? 1 : 0
  project = var.project_id
  role    = "roles/storage.admin"
  member  = "serviceAccount:${google_service_account.app_workload.email}"
}

resource "google_project_iam_member" "app_secret_accessor" {
  count   = var.enable_overprivileged_workload_identity ? 1 : 0
  project = var.project_id
  role    = "roles/secretmanager.secretAccessor"
  member  = "serviceAccount:${google_service_account.app_workload.email}"
}

resource "google_storage_bucket" "documents" {
  name                        = local.bucket_name
  location                    = var.region
  project                     = var.project_id
  force_destroy               = true
  uniform_bucket_level_access = true
  labels                      = var.labels
}

resource "google_container_cluster" "primary" {
  name     = local.cluster_name
  location = var.region
  project  = var.project_id

  network    = google_compute_network.lab.id
  subnetwork = google_compute_subnetwork.lab.id

  remove_default_node_pool = true
  initial_node_count       = 1
  deletion_protection      = false

  logging_service    = "logging.googleapis.com/kubernetes"
  monitoring_service = "monitoring.googleapis.com/kubernetes"

  workload_identity_config {
    workload_pool = "${var.project_id}.svc.id.goog"
  }

  ip_allocation_policy {
    cluster_secondary_range_name  = "pods"
    services_secondary_range_name = "services"
  }

  release_channel {
    channel = "REGULAR"
  }

  depends_on = [google_project_service.apis]
}

resource "google_container_node_pool" "default" {
  name       = "${local.cluster_name}-np"
  project    = var.project_id
  cluster    = google_container_cluster.primary.name
  location   = var.region
  node_count = var.node_count

  node_config {
    machine_type = var.node_machine_type
    oauth_scopes = ["https://www.googleapis.com/auth/cloud-platform"]
    labels       = var.labels
    tags         = ["gke-eek", "research"]

    workload_metadata_config {
      mode = "GKE_METADATA"
    }
  }
}

data "google_client_config" "default" {}

provider "kubernetes" {
  host                   = "https://${google_container_cluster.primary.endpoint}"
  token                  = data.google_client_config.default.access_token
  cluster_ca_certificate = base64decode(google_container_cluster.primary.master_auth[0].cluster_ca_certificate)
}

provider "helm" {
  kubernetes {
    host                   = "https://${google_container_cluster.primary.endpoint}"
    token                  = data.google_client_config.default.access_token
    cluster_ca_certificate = base64decode(google_container_cluster.primary.master_auth[0].cluster_ca_certificate)
  }
}

resource "kubernetes_namespace" "app" {
  count = var.deploy_sample_app ? 1 : 0

  metadata {
    name = var.app_namespace
    labels = merge(var.labels, {
      purpose = "research-lab"
    })
  }

  depends_on = [google_container_node_pool.default]
}

resource "helm_release" "sample_app" {
  count            = var.deploy_sample_app ? 1 : 0
  name             = "gke-eek"
  namespace        = kubernetes_namespace.app[0].metadata[0].name
  chart            = "${path.module}/../charts/gke-eek"
  create_namespace = false
  wait             = true
  timeout          = 600

  values = [
    yamlencode(local.chart_values),
  ]

  depends_on = [
    google_container_node_pool.default,
    kubernetes_namespace.app,
  ]
}
