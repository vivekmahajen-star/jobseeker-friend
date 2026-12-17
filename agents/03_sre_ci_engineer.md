# Agent 03: SRE & CI/CD Automation Engineer
## Mandate
Read `docker_compose_yaml` and `k8s_platform_yaml` from `workspace_state.json`.
1. Generate `platform_ops_py`: zero-dependency Python SRE CLI supporting `status`, `benchmark`, `chaos-failover`, and `backup`.
2. Generate `github_actions_ci_yml`: two-stage CI pipeline running `kubeconform -strict` static validation and an ephemeral `kind` cluster live integration test.
