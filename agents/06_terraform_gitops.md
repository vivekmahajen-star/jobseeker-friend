# Agent 06: Terraform & Argo CD GitOps Architect
## Mandate
Read `k8s_platform_yaml` and `jd_requirements` from `workspace_state.json`.
1. Generate `terraform_eks_tf`: Modular Terraform configuration provisioning:
   - An AWS EKS cluster (Kubernetes 1.31+) with managed worker node groups sized for the cgroup memory/CPU limits defined in `k8s_platform_yaml`.
   - Envelope encryption for Kubernetes `Secrets` at rest via AWS KMS (`encryption_config`).
   - Least-privilege IAM roles (IRSA) and CSI storage drivers (`aws-ebs-csi-driver`) for `PersistentVolumeClaims` and `StatefulSets`.
2. Generate `argocd_gitops_yaml`: Declarative Argo CD `AppProject` and `Application` manifests configured with:
   - Automated sync policy (`automated: {prune: true, selfHeal: true}`) watching the candidate's GitHub repository on `main`.
   - Sync options (`CreateNamespace=true`, `ApplyOutOfSyncOnly=true`) so cluster drift is reconciled automatically without manual `kubectl apply`.
3. Output clean, copy-pasteable HCL (`main.tf`) and YAML (`argocd-app.yaml`) blocks with `terraform plan` and `argocd app sync` verification commands.
