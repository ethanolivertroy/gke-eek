# Validation Guide

Use this guide to verify that the lab is behaving as intended.

## Baseline checks

1. Terraform plans cleanly with your project variables.
2. The GKE cluster comes up with the expected node pools and service accounts.
3. Helm installs the application and all pods become healthy.
4. The sample app loads, seeded documents are visible, and the chat endpoint works.

## Scenario validation pattern

Each scenario should be validated in three steps:

1. Confirm the misconfiguration exists.
2. Prove the application or workload can exercise the risky path.
3. Confirm the expected evidence appears in GCP or Kubernetes logs.

## Evidence sources

- Kubernetes events and workload logs
- GKE control plane logs
- Cloud Audit Logs
- IAM access activity
- Cloud Storage access records where applicable

## Secure-state validation

After changing the scenario toggle or applying the secure profile:

1. Re-run the risky action.
2. Confirm access or behavior is denied.
3. Confirm the app still functions within the intended least-privilege path.
