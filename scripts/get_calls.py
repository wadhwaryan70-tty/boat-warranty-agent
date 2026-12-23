"""Shows recent calls: transcript, tool calls and params, latency per turn, cost.
Usage: python3 scripts/get_calls.py [how_many | execution_id]
Full replies are saved to calls/ (ignored by git). Keys and the transfer number are masked.
"""
import json
import sys

from common import ROOT, load_env, request
from deploy_agent import API, redact


def main():
    env = load_env()
    key, agent_id = env.get("BOLNA_API_KEY"), env.get("AGENT_ID")
    if not key:
        raise SystemExit("BOLNA_API_KEY is empty in .env")

    def get(path):
        status, reply, _ = request("GET", API + path, token=key)
        if status != 200:
            print("GET %s returned %s" % (path.split("?")[0], status))
            return {}
        return reply

    def show(value):
        return redact(json.dumps(value, ensure_ascii=False), env)

    arg = sys.argv[1] if len(sys.argv) > 1 else "3"
    if arg.isdigit():
        if not agent_id:
            raise SystemExit("AGENT_ID is empty in .env")
        listing = get("/v2/agent/%s/executions?page_number=1&page_size=%s" % (agent_id, min(int(arg), 50)))
        ids = [e["id"] for e in listing.get("data", [])]
    else:
        ids = [arg]
    if not ids:
        print("No calls found.")
    out = ROOT / "calls"
    out.mkdir(exist_ok=True)

    for call_id in ids:
        call = get("/executions/%s" % call_id)
        debug = get("/executions/%s/debug?include=execution,progression,logs" % call_id)
        (out / (call_id + ".json")).write_text(redact(json.dumps({"call": call, "debug": debug}, indent=2), env))
        print("\n=== %s  %s  %s" % (call_id, call.get("created_at"), call.get("status")))
        print("Seconds:", call.get("conversation_duration"), "| ended:", call.get("termination_reason"))
        print("Cost (US cents):", call.get("total_cost"), show(call.get("cost_breakdown")))
        print("\nTranscript:\n" + redact(str(call.get("transcript")), env))

        progression = debug.get("progression") or {}
        print("\nTool calls:")
        for item in progression.get("transcript", []):
            if item.get("kind") == "function_call":
                print(" ", item.get("tool_name"), "| status", item.get("status"), item.get("response_status_code"),
                      "|", item.get("tool_latency_ms"), "ms |", redact(str(item.get("text")), env))
        for log in debug.get("logs", []):
            if log.get("component") == "function_call" and log.get("type") == "request":
                print("  sent:", redact(str(log.get("data")), env))

        print("\nLatency per turn (ms):")
        for turn in progression.get("turns", []):
            print("  turn %s: speech end %s | LLM %s | to first audio %s" % (
                turn.get("turn_id"), turn.get("asr_end_to_user_end_ms"), turn.get("llm_duration_ms"),
                turn.get("agent_speech_to_tts_first_audio_ms")))
        if not progression.get("turns"):
            print(" ", show(call.get("latency_data")))


if __name__ == "__main__":
    main()
