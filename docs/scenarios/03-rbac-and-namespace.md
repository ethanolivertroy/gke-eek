# Scenario 03: Weak RBAC And Namespace Isolation

## Objective

Show how weak Kubernetes RBAC or overly broad namespace access expands the blast radius after app compromise.

## Misconfiguration

- The app service account can read more Kubernetes resources than it needs.
- Namespace boundaries are weak or absent for supporting services.

## Research steps

1. Inspect role bindings and cluster role bindings.
2. From the app workload context, enumerate accessible resources.
3. Confirm access to unrelated secrets, config, or workloads.
4. Review Kubernetes audit or workload evidence.

## Secure target state

- Use least-privilege roles.
- Scope access to a single namespace.
- Separate supporting services into distinct trust zones.
