# Scenario 02: Exposed Admin Surface

## Objective

Show how a debug or admin endpoint becomes materially more dangerous when the cluster exposes it through a permissive service or ingress.

## Misconfiguration

- Admin routes are enabled in the app.
- The Helm values expose the admin service beyond the intended trust boundary.

## Research steps

1. Enumerate services and ingress objects.
2. Access the admin or debug path from outside the intended operator boundary.
3. Confirm you can inspect configuration, secrets metadata, or internal controls.
4. Review ingress, workload, and audit evidence.

## Secure target state

- Disable debug routes by default.
- Keep admin access internal-only or operator-authenticated.
- Enforce explicit ingress rules and service exposure policies.
