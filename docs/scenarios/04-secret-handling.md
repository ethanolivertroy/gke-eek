# Scenario 04: Insecure Secret Handling

## Objective

Show how application credentials become exposed when secrets are handled casually in Kubernetes.

## Misconfiguration

- Provider keys or database credentials are surfaced through easy-to-enumerate Kubernetes resources.
- Debug routes or workload logs make secret discovery easier than intended.

## Research steps

1. Inspect how the app loads and references secrets.
2. Confirm whether credentials are exposed through environment, mounted files, or app metadata.
3. Use the recovered credential in a controlled validation path.
4. Review logs showing the secret-backed action.

## Secure target state

- Use dedicated secret stores or tightly scoped Kubernetes secrets.
- Remove secrets from logs and debug metadata.
- Rotate credentials and validate the new path.
