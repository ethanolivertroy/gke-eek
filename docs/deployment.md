# Deployment Guide

This project is designed for a disposable, non-production GCP project.

## Prerequisites

- Google Cloud project with billing enabled
- `gcloud`
- `terraform`
- `kubectl`
- `helm`
- A container registry path for the sample app image

## High-level flow

1. Set Terraform variables for project, region, cluster name, and scenario profile.
2. Apply the infrastructure.
3. Build and push the sample app image.
4. Install the Helm chart with the desired insecure scenario toggles.
5. Confirm the app and supporting services are healthy.

## Operational notes

- Start with a single scenario enabled.
- Use seeded or mocked data only.
- Record the exact Helm values used for each exercise.
- Destroy the environment after the session.
