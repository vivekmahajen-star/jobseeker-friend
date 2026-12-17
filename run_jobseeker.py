#!/usr/bin/env python3
"""
Interactive CLI Runner for jobseeker-friend.
Ingests a resume file and job description file, executes the 6-agent pipeline
against LiteLLM, and exports human-readable Markdown/YAML artifacts into outputs/.
"""

import argparse
import json
import os
import sys
import orchestrator

EXPORT_MAP = {
    "01_ats_gap_scorecard.md": "ats_gap_analyst_output",
    "02_infra_architect_manifests.md": "infra_architect_output",
    "03_sre_cli_and_cicd.md": "sre_ci_engineer_output",
    "04_interview_100_qna_and_star.md": "interview_coach_output",
    "05_tailored_resume_and_portfolio.md": "portfolio_packager_output",
    "06_terraform_and_argocd.md": "terraform_gitops_agent_output",
}

def main():
    parser = argparse.ArgumentParser(description="Run jobseeker-friend on a Resume + Job Description")
    parser.add_argument("--resume", default="sample_resume.txt", help="Path to resume (.txt or .md)")
    parser.add_argument("--jd", default="sample_jd.txt", help="Path to job description (.txt or .md)")
    parser.add_argument("--out-dir", default="outputs", help="Directory to export generated files")
    args = parser.parse_args()

    if not os.path.isfile(args.resume):
        sys.exit(f"[ERROR] Resume file not found: {args.resume}")
    if not os.path.isfile(args.jd):
        sys.exit(f"[ERROR] Job description file not found: {args.jd}")

    with open(args.resume, "r", encoding="utf-8-sig") as rf:
        resume_text = rf.read().strip()
    with open(args.jd, "r", encoding="utf-8-sig") as jf:
        jd_text = jf.read().strip()

    # Reset workspace_state.json for a clean run
    state = {"raw_resume": resume_text, "raw_jd": jd_text}
    with open(orchestrator.STATE_FILE, "w", encoding="utf-8") as sf:
        json.dump(state, sf, indent=2)

    print(f"[INFO] Loaded resume ({len(resume_text)} chars) and JD ({len(jd_text)} chars).")
    print(f"[INFO] Target Gateway: {orchestrator.GATEWAY_URL} (Model: {orchestrator.MODEL})\n")

    import urllib.request
    try:
        urllib.request.urlopen(orchestrator.GATEWAY_URL.replace("/v1/chat/completions", "/health/readiness"), timeout=5)
    except Exception as e:
        sys.exit(f"[ERROR] Cannot reach LiteLLM gateway at {orchestrator.GATEWAY_URL}. Start 'kubectl port-forward svc/litellm-service 4000:4000' first.\nDetails: {e}")

    orchestrator.run_pipeline()

    with open(orchestrator.STATE_FILE, "r", encoding="utf-8-sig") as sf:
        final_state = json.load(sf)

    os.makedirs(args.out_dir, exist_ok=True)
    print(f"\n=== EXPORTING GENERATED ARTIFACTS TO '{args.out_dir}/' ===")
    for filename, state_key in EXPORT_MAP.items():
        content = final_state.get(state_key, "")
        if content:
            out_path = os.path.join(args.out_dir, filename)
            with open(out_path, "w", encoding="utf-8") as out_f:
                out_f.write(content + "\n")
            print(f"  [SAVED] {out_path} ({len(content)} chars)")

if __name__ == "__main__":
    main()
