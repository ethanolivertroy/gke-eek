# GKE EEK Infrastructure

This Terraform stack provisions the cloud side of the research lab:

- a dedicated VPC and subnet
- a regional GKE Standard cluster with workload identity enabled
- a storage bucket for seeded AI documents
- a GCP service account for the sample app
- optional Helm deployment of the sample AI app chart

The defaults intentionally enable insecure scenarios so the lab behaves like a misconfigured environment out of the box.

## Scenarios

The stack and chart line up around four toggles:

- `enable_overprivileged_workload_identity`: binds the app identity to broad GCP roles
- `enable_overprivileged_cluster_rbac`: binds the app service account to `cluster-admin`
- `enable_public_admin_service`: exposes the admin surface through a public `LoadBalancer`
- `enable_weak_network_policy`: skips the restrictive NetworkPolicy
- `enable_inline_secret_handling`: places the LLM key in a `ConfigMap` instead of a `Secret`
- `lab_scenario_profile`: sets the scenario label surfaced inside the sample app

## Usage

```bash
cd infra
cp terraform.tfvars.example terraform.tfvars
terraform init
terraform plan
terraform apply
```

After apply, use the output command to fetch `kubectl` credentials.

## Notes

- The node pool uses `cloud-platform` scope to keep the lab flexible for research. Tighten that before using this as a secure baseline.
- The bucket is marked `force_destroy = true` because the lab is intended to be disposable.
- The app chart is deployed from `../charts/gke-eek` when `deploy_sample_app = true`.
