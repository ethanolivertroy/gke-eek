# Lab Guide

This directory contains the operating guide for the GKE security lab.

## Contents

- `deployment.md`: Provisioning flow and operational notes.
- `validation.md`: Validation flow and expected evidence.
- `scenarios/`: Scenario-specific walk-throughs.

## Research flow

1. Provision an isolated GCP project and GKE cluster.
2. Deploy the sample AI app with the default scenario profile.
3. Pick one scenario and confirm the misconfiguration exists.
4. Trigger or inspect the scenario from the app or cluster layer.
5. Collect evidence from Kubernetes and GCP logs.
6. Apply the secure target state and confirm the issue is gone.

## Design boundaries

- The sample app is a supporting workload, not the primary research subject.
- External SaaS integrations are mocked or seeded.
- Detections rely on native GCP and Kubernetes sources in v1.
