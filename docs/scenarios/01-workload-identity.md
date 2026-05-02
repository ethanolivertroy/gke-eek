# Scenario 01: Overprivileged Workload Identity

## Objective

Show how a GKE workload identity or Kubernetes service account can give the sample app broader cloud access than intended.

## Misconfiguration

- The app binds to a Google service account with broad storage access.
- The document ingestion path can read from more buckets than the app should need.

## Research steps

1. Inspect the pod service account and workload identity binding.
2. Trigger document sync from the app.
3. Confirm the app can access data outside its expected scope.
4. Review the corresponding cloud access logs.

## Secure target state

- Separate ingestion and runtime identities.
- Restrict storage permissions to a single bucket or prefix.
- Keep the app functional with narrowly scoped IAM.
