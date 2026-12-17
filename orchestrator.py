#!/usr/bin/env python3
"""
Extensible Multi-Agent Orchestrator for jobseeker-friend.
Resolves agent dependencies dynamically from agents_registry.yaml and executes
each specialized agent against a shared workspace_state.json context bus.
"""

import json
import os
import re
import urllib.request

GATEWAY_URL = os.getenv("LITELLM_URL", "http://localhost:4000/v1/chat/completions")
API_KEY = os.getenv("LITELLM_MASTER_KEY", "sk-shasta-intel-lab-2026-998877")
MODEL = os.getenv("AGENT_MODEL", "enterprise-llm")
STATE_FILE = "workspace_state.json"

def load_registry_agents(path="agents_registry.yaml"):
    agents = []
    current = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line.startswith("#") or not line:
                continue
            if line.startswith("- id:"):
                if current:
                    agents.append(current)
                current = {"id": line.split(":", 1)[1].strip()}
            elif line.startswith("name:"):
                current["name"] = line.split(":", 1)[1].strip().strip('"')
            elif line.startswith("spec_file:"):
                current["spec_file"] = line.split(":", 1)[1].strip().strip('"')
            elif line.startswith("depends_on:"):
                current["depends_on"] = re.findall(r'"([^"]+)"', line)
            elif line.startswith("produces:"):
                current["produces"] = re.findall(r'"([^"]+)"', line)
        if current:
            agents.append(current)
    return agents

def call_agent_llm(system_prompt, context_payload):
    body = json.dumps({
        "model": MODEL, "max_tokens": int(os.getenv("AGENT_MAX_TOKENS", "600")),
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Shared Workspace State:\n{json.dumps(context_payload, separators=(",", ":"))}"},
        ],
    }).encode("utf-8")
    req = urllib.request.Request(
        GATEWAY_URL,
        data=body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]

def run_pipeline():
    if not os.path.exists(STATE_FILE):
        print(f"[INFO] Initializing template {STATE_FILE}. Populate 'raw_resume' and 'raw_jd' to run.")
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump({"raw_resume": "", "raw_jd": ""}, f, indent=2)
        return

    with open(STATE_FILE, "r", encoding="utf-8-sig") as f:
        state = json.load(f)

    agents = load_registry_agents()
    pending = list(agents)

    while pending:
        progressed = False
        for agent in list(pending):
            if all(k in state and state[k] for k in agent.get("depends_on", [])):
                print(f"[RUN] {agent['name']} ({agent['id']}) -> produces {agent['produces']}")
                with open(agent["spec_file"], "r", encoding="utf-8") as sf:
                    spec = sf.read()
                inputs = {k: state[k] for k in agent["depends_on"]}
                output = call_agent_llm(spec, inputs)
                state[f"{agent['id']}_output"] = output
                for key in agent["produces"]:
                    state[key] = output
                with open(STATE_FILE, "w", encoding="utf-8") as f:
                    json.dump(state, f, indent=2)
                pending.remove(agent)
                progressed = True
        if not progressed:
            missing = {a["id"]: [d for d in a["depends_on"] if not state.get(d)] for a in pending}
            print(f"[HALT] Unsatisfied dependencies: {missing}")
            break

if __name__ == "__main__":
    run_pipeline()

