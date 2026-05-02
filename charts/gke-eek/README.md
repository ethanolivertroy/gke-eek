# gke-eek Helm Chart

This chart deploys the simple AI sample app used by the GKE EEK research lab.

## Scenario toggles

- `scenarios.overprivilegedWorkloadIdentity.enabled`: annotate the workload with a GCP service account
- `scenarios.overprivilegedClusterRbac.enabled`: bind the app service account to `cluster-admin`
- `scenarios.publicAdminService.enabled`: create a public admin `LoadBalancer`
- `scenarios.weakNetworkPolicy.enabled`: skip the restrictive NetworkPolicy
- `scenarios.inlineSecrets.enabled`: put the LLM key in a `ConfigMap`

## Install

```bash
helm install gke-eek ./charts/gke-eek --namespace research-lab --create-namespace
```
