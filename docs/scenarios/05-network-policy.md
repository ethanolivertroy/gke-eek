# Scenario 05: Permissive East-West Traffic

## Objective

Show how a lack of network segmentation inside the cluster makes pivoting between workloads easier.

## Misconfiguration

- The namespace has no restrictive network policy.
- Supporting services trust all in-namespace traffic.

## Research steps

1. Inspect active network policies.
2. From the app pod, attempt access to internal services and data stores.
3. Confirm communication succeeds where a segmented design would block it.
4. Review workload and network-adjacent logs.

## Secure target state

- Apply deny-by-default network policies.
- Explicitly allow only required service-to-service paths.
- Re-test the app to confirm required traffic still succeeds.
