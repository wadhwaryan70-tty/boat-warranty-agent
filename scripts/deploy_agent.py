"""Creates the Bolna agent, or updates it if AGENT_ID is set, then reads it back.
Usage: python3 scripts/deploy_agent.py [--dry-run]
Reads agent/config.json, agent/prompt.md, agent/tools/*.json and .env. Never prints keys.
"""
import json
import re
import sys

from common import ROOT, load_env, request, save_env_value

API = "https://api.bolna.ai"
PLACEHOLDER = re.compile(r"\$\{([A-Z_]+)\}")


def fill(value, env, missing):
    if isinstance(value, dict):
        return {k: fill(v, env, missing) for k, v in value.items()}
    if isinstance(value, list):
        return [fill(v, env, missing) for v in value]
    if isinstance(value, str):
        def swap(match):
            if not env.get(match.group(1)):
                missing.add(match.group(1))
            return env.get(match.group(1), "")
        return PLACEHOLDER.sub(swap, value)
    return value


def redact(text, env):
    for name, value in env.items():
        if name != "AGENT_ID" and len(value) > 5:
            text = text.replace(value, "<%s>" % name)
    return text


def build_tools():
    tools, params = [], {}
    for path in sorted((ROOT / "agent" / "tools").glob("*.json")):
        data = json.loads(path.read_text())
        entry = {k: v for k, v in data.items() if k != "value"}
        tools.append(entry)
        params[data["name"]] = data.get("value", {})
    return {"tools": tools, "tools_params": params}


def main():
    env = load_env()
    prompt = (ROOT / "agent" / "prompt.md").read_text().strip()
    if prompt.startswith("Not written yet"):
        raise SystemExit("agent/prompt.md is not written yet. Nothing sent.")
    config = json.loads((ROOT / "agent" / "config.json").read_text())
    config["tasks"][0]["tools_config"]["api_tools"] = build_tools()

    missing = set()
    config = fill(config, env, missing)
    if missing:
        raise SystemExit("Empty in .env: %s. Nothing sent." % ", ".join(sorted(missing)))
    if "TO_BE_CHOSEN" in json.dumps(config):
        raise SystemExit("agent/config.json still has TO_BE_CHOSEN values. Nothing sent.")
    body = {"agent_config": config, "agent_prompts": {"task_1": {"system_prompt": prompt}}}

    if "--dry-run" in sys.argv:
        print(redact(json.dumps(body, indent=2), env))
        return

    key = env.get("BOLNA_API_KEY")
    if not key:
        raise SystemExit("BOLNA_API_KEY is empty in .env")

    agent_id = env.get("AGENT_ID")
    method, url = ("PUT", "%s/v2/agent/%s" % (API, agent_id)) if agent_id else ("POST", API + "/v2/agent")
    status, reply, _ = request(method, url, token=key, body=body)
    if status not in (200, 201):
        raise SystemExit("%s failed: %s %s" % (method, status, redact(json.dumps(reply), env)))
    if not agent_id:
        agent_id = reply["agent_id"]
        save_env_value("AGENT_ID", agent_id)

    status, saved, _ = request("GET", "%s/v2/agent/%s" % (API, agent_id), token=key)
    if status != 200:
        raise SystemExit("Saved, but read back failed: %s" % status)
    tools_config = (saved.get("tasks") or saved["agent_config"]["tasks"])[0]["tools_config"]
    llm = tools_config.get("llm_agent", {})
    llm = llm.get("llm_config", llm)
    stt = tools_config.get("transcriber", {})
    tts = tools_config.get("synthesizer", {})
    print("Agent ID:", agent_id)
    print("LLM:", llm.get("provider"), llm.get("model"))
    print("STT:", stt.get("provider"), stt.get("model"))
    print("TTS:", tts.get("provider"), tts.get("provider_config", {}).get("model"),
          tts.get("provider_config", {}).get("voice"))
    for label, block in (("LLM", llm), ("STT", stt), ("TTS", tts)):
        print("%s fallbacks:" % label, redact(json.dumps(block.get("fallbacks")), env))
    api_tools = tools_config.get("api_tools") or {}
    print("Tools:", ", ".join(t.get("name", "?") for t in api_tools.get("tools", [])))


if __name__ == "__main__":
    main()
