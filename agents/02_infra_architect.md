# Agent 02: Docker & Kubernetes Architect
## Mandate
Read `jd_requirements` and `gap_scorecard` from `workspace_state.json`.
1. Generate `docker_compose_yaml`: multi-service local stack with `healthcheck`, cgroup resource limits, isolated network, and named volumes.
2. Generate `k8s_platform_yaml`: production Kubernetes manifests (`Deployments`, `StatefulSets` with `volumeClaimTemplates`, `Services`, `CoreDNS`, `Secrets`, `ResourceQuota`, `PodDisruptionBudget`, `startupProbe`, `readinessProbe`).
3. Generate `network_policies_yaml`: zero-trust `NetworkPolicy` isolating backend pods so only authorized gateways can connect.
