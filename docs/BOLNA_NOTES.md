# Bolna docs, read 23 December 2026

From the public docs. Not yet tested against the API.

Base: https://www.bolna.ai/docs/ (paths below are relative). Skill s.3 and 4b.

**Surprises that change the build**
- `task_config.call_terminate` defaults to 90 s and `hangup_after_silence` to 10 s. Set both (api-reference/agent/v2/create.md).
- A tool reply with an `error` field counts as a failed call, even with HTTP 200. Use that field only for real failures (troubleshooting/debugging/summary-tab.md).
- Missing/empty optional parameter in `%(x)s`: not documented. Make params required or test it early (tool-calling/custom-function-schema.md).
- The API reference types only transfer_call in `api_tools`. The custom_task API shape appears in graph-agent/tools-and-rag.md: `tools[]` + `tools_params{name:{method,url,param,headers,api_token}}`; dashboard docs nest these under `value` (tool-calling/custom-function-schema.md).
- `PUT` replaces the whole agent; send the full body every time (api-reference/agent/v2/patch_update.md).
- Trial accounts can only phone OTP-verified numbers (agent-setup/overview.md).
- Widget key creation can fail with "web calls not turned on for your account" (422); try it early (api-reference/web-widget/create.md).

**Differences / additions: section 3**
- Endpoints, Bearer header, create/update/read/executions/debug/call paths all match.
- Body also needs `tasks[0].task_type`, `toolchain`, `task_config`; input/output need provider+format (create.md above).
- `key`, `name`, `description`, `parameters`, `pre_call_message` match; `pre_call_message` may be a per-language map (customizations/auto-switch-multilingual-messages.md).
- GET sends `param` as query, POST as body; only GET/POST; `api_token` is the Authorization value; also `%(x)i`, `%(x)f` (tool-calling/custom-function-schema.md).
- Tool timeout: exists, value not documented. Agent behaviour on non-2xx: not documented (troubleshooting/debugging/playbooks.md).
- Transfer: `param` needs `call_transfer_number` and `call_sid:"%(call_sid)s"` (graph-agent/tools-and-rag.md). API ref says `param` is stringified JSON, guide shows an object (create.md).
- "Transfer works only on a real phone call, not in Chat": not documented; transfer on web calls also not documented (tool-calling/transfer-calls.md).
- LLM temperature 0.2 is rejected on GPT-5 models (must be 1; default model gpt-5.4-mini). For 0.2 use e.g. gpt-4.1-mini. `max_tokens` defaults to 100 (create.md).
- Bad LLM provider/model is accepted at create and fails only on a call (create.md).
- STT `language` is "hi", not "hi-IN"; Sarvam model `saaras:v4`; only v4 reads keywords; boosts `word:N` are stripped except Deepgram nova-2 and Smallest (create.md, customizations/asr-keywords-and-context.md).
- Many TTS providers need `provider_config.language`; Sarvam needs voice, voice_id, model, language; v3 and v4-flash voices are not interchangeable (create.md, sarvam-voice.md).
- Multilingual needs 2+ languages: matches. Per-language `system_prompt`, `welcome_message` exist (create.md).
- Fallbacks match, plus: LLM fallback only openai/azure/bedrock/sarvam/custom/Bolna-hosted; no nesting; use shows in `usage_breakdown.fallback_usage` (customizations/fallback-models.md).
- Debug endpoint: `?include=execution,progression,logs`; `execution` omits transcript and termination_reason, so also call GET /executions/{id} (api-reference/executions/get_execution_debug.md).
- Executions list: page_size max 50; from/to together, max 7 days (api-reference/executions/get_executions.md).

**Differences / additions: section 4b**
- Widget matches (Developers > Web widget, public pk_ key, two lines, no server) (developer-resources/sdks/web-widget.md).
- Use the full hostname (`user.github.io`, no scheme or path); `*.github.io` is refused (same page).
- Defaults per key: 3 calls/min and 20/day per visitor IP, 30/min, 500/day, 600 s per call (range 60-1800) (same page).
- Keys can also be made by API: POST /web-call/public-keys (api-reference/web-widget/create.md).
- Dashboard has "Web Call" and "Chat with agent" tests (agent-setup/overview.md). Hosted shareable call link: not documented.

# Bolna API notes (docs read 2026-12-23). Base https://api.bolna.ai, header Authorization: Bearer <key>
D=https://www.bolna.ai/docs

## Create / update  ($D/api-reference/agent/v2/create.md, update.md)
POST /v2/agent -> 201 {agent_id, state:"created", version_id}
PUT /v2/agent/{agent_id} -> 200 {agent_id, status:"updated"}; FULL replace, same body
PATCH /v2/agent/{agent_id} (patch_update.md): only agent_name, agent_welcome_message, webhook_url, synthesizer, ingest_source_config, telephony_provider, calling_guardrails, call_summary_enabled (all in agent_config), agent_prompts
Required: agent_config{agent_name, tasks}, agent_prompts{task_1.system_prompt}; tools_config{llm_agent, synthesizer, transcriber, input, output}; input/output {provider, format}; synthesizer {provider, provider_config}; transcriber {provider, model, language}; toolchain {execution, pipelines}

```json
{"agent_config":{"agent_name":"..","agent_welcome_message":"..","webhook_url":null,
 "tasks":[{"task_type":"conversation",
  "toolchain":{"execution":"sequential","pipelines":[["transcriber","llm","synthesizer"]]},
  "tools_config":{
   "llm_agent":{"agent_type":"simple_llm_agent","agent_flow_type":"streaming",
     "llm_config":{"provider":"openai","model":"gpt-4.1-mini","max_tokens":150,"temperature":0.2,"fallbacks":[{"provider":"azure","model":"azure/gpt-4.1-mini"}]}},
   "transcriber":{"provider":"deepgram","model":"nova-3","language":"en","stream":true,"encoding":"linear16","sampling_rate":16000,"endpointing":250,"keywords":"a,b","fallbacks":[{"provider":"sarvam","model":"saaras:v4"}]},
   "synthesizer":{"provider":"elevenlabs","provider_config":{"voice":"..","voice_id":"..","model":"eleven_v4_turbo"},"stream":true,"buffer_size":250,"audio_format":"wav","fallbacks":[{"provider":"cartesia","provider_config":{"voice":"..","voice_id":"..","model":"sonic-3","language":"en"}}]},
   "input":{"provider":"plivo","format":"wav"},"output":{"provider":"plivo","format":"wav"},
   "api_tools":{"tools":[],"tools_params":{}},
   "multilingual_config":null},
  "task_config":{"call_terminate":600,"hangup_after_silence":15,"number_of_words_for_interruption":2,"incremental_delay":400,"check_if_user_online":true,"trigger_user_online_message_after":8}}]},
 "agent_prompts":{"task_1":{"system_prompt":".."}}}
```
llm defaults: max_tokens 100, temperature 0.1. GPT-5* require temperature 1.
multilingual_config: {enabled, active_language, languages:{code:{transcriber,synthesizer,system_prompt,handoff_message,agent_name,welcome_message}}, switch_tool_description} (>=2 languages)

## Settings (create.md)
task_config: hangup_after_silence(10) call_terminate(90, seconds) number_of_words_for_interruption(2) incremental_delay(400) hangup_after_LLMCall(false) call_cancellation_prompt call_hangup_message(string or {lang:msg}) interruptible_hangup_message(false) check_if_user_online(true) trigger_user_online_message_after(10) backchanneling, backchanneling_message_gap, backchanneling_start_delay, ambient_noise, ambient_noise_track, voicemail, voicemail_detection_duration, welcome_message_delay(0-1000), noise_cancellation_level(60-100|null), dtmf_enabled, auto_reschedule, inbound_limit, inbound_ring_duration, disallow_unknown_numbers, whitelist_phone_numbers
transcriber: endpointing(500 ms)

## Agent read ($D/api-reference/agent/v2/get.md)
GET /v2/agent/{agent_id}

## Custom tool
API shape ($D/graph-agent/tools-and-rag.md; the only API-shape example of custom_task found, shown for graph agents):
```json
"api_tools":{
 "tools":[{"key":"custom_task","name":"lookup","description":"..","pre_call_message":"One moment.",
   "parameters":{"type":"object","properties":{"serial":{"type":"string","description":".."}},"required":["serial"]}}],
 "tools_params":{"lookup":{"method":"POST","url":"https://..","param":{"serial":"%(serial)s"},"headers":{},"api_token":"Bearer .."}}}
```
Dashboard single-object shape ($D/tool-calling/custom-function-schema.md): {name,description,pre_call_message,parameters,key,value:{method,param,url,api_token,headers,pre_call_webhook_url,pre_call_webhook_param}}
- GET: param -> query string; POST: param -> request body. Only GET/POST. api_token = Authorization header value.
- %(x)s string, %(x)i integer, %(x)f float; names match exactly.
- pre_call_message: string or {"en":..,"hi":..} ($D/customizations/auto-switch-multilingual-messages.md)
- Failure = unreachable OR response body has `error` field, even with 200 ($D/troubleshooting/debugging/summary-tab.md)
- Timeout exists (warning row); value NOT documented ($D/troubleshooting/debugging/playbooks.md)
- Missing/empty optional param: NOT documented. Agent behaviour on non-2xx: NOT documented.
- Caller IPs 13.203.39.153, 13.126.9.249, 13.202.133.53 ($D/tool-calling/custom-function-calls.md)

## Transfer call ($D/tool-calling/transfer-calls.md, graph-agent/tools-and-rag.md)
```json
tools: {"key":"transfer_call","name":"transfer_call_main","description":"..","pre_call_message":".."}
tools_params: {"transfer_call_main":{"method":"POST","url":null,"param":{"call_sid":"%(call_sid)s","call_transfer_number":"+91XXXXXXXXXX"}}}
```
API ref types `param` as a stringified JSON string; guide shows an object (create.md). SIP trunk only: param.ring_timeout 1-120.

## Fallbacks ($D/customizations/fallback-models.md)
llm_config.fallbacks (providers openai, azure, bedrock, sarvam, custom, Bolna hosted only), transcriber.fallbacks, synthesizer.fallbacks. API only. Execution shows usage_breakdown.fallback_usage[{component,provider,model,reason,usage}]

## Providers (create.md "Supported providers")
LLM: openai gpt-5.4-mini|gpt-5.6-sol/terra/luna|gpt-5.5|gpt-5.4|gpt-4.1|gpt-4.1-mini|gpt-4o; azure-openai azure/<dep>; anthropic claude-sonnet-5|claude-haiku-4-5-20251001|claude-opus-4-8|claude-fable-5; google gemini-2.5-flash|2.5-pro|2.5-flash-lite|3.x; deepseek deepseek-v4-flash/pro; sarvam sarvam-105b-conversations; bedrock bedrock/gpt-5.6-luna; openrouter; custom; groq etc.
STT: deepgram nova-3|nova-2*|flux-general-en/multi; sarvam saaras:v4|v3; openai gpt-realtime-whisper; azure azure; elevenlabs scribe_v2_realtime; assembly universal-3-6-pro; gladia solaria-1; smallest pulse; soniox stt-rt-v5/v6; gemini gemini-3.5-transcribe-live; google latest_long. language = "hi" not "hi-IN".
TTS: elevenlabs eleven_v4_turbo|flash_v2_5|multilingual_v2|v3_conversational; cartesia sonic-3.5|3.6|3; sarvam bulbul:v4-flash|v3; smallest lightning_v3.1(_pro); deepgram aura-2; polly; azuretts neural; rime mistv2|arcana; maya; kalpa; navana; soniox tts-rt-v2; openai tts-1.
provider_config.language required for cartesia, sarvam, smallest, rime, azuretts, gemini, soniox, navana, polly. Sarvam needs voice, voice_id, model, language. Voices: GET endpoints in $D/api-reference/voice/get_all.md, get_providers.md

## Web call
Dashboard test: Chat with agent / Web Call / Get a call from agent ($D/agent-setup/overview.md)
Widget ($D/developer-resources/sdks/web-widget.md):
<bolna-widget agent-id="ID" public-key="pk_..." variant="pill"></bolna-widget>
<script src="https://cdn.jsdelivr.net/gh/bolna-ai/web-call@v3.2.0/dist/bolna-widget.min.js" async></script>
Key: Developers > Web widget, or POST /web-call/public-keys {name, allowed_domains, allowed_variables, per_minute_limit(30), per_day_limit(500), per_ip_minute_limit(3), per_ip_day_limit(20), max_concurrent_calls, max_call_seconds(600, 60-1800)} ($D/api-reference/web-widget/create.md)
SDK with own backend: POST /web-call/session {agent_id,user_data} ($D/developer-resources/sdks/web-call.md)
Hosted shareable call link: not documented.

## Executions
List: GET /v2/agent/{agent_id}/executions?page_number&page_size(max 50)&status&from&to&agent_version_id -> {page_number,page_size,total,has_more,data[]}; from/to together, <=7 days ($D/api-reference/executions/get_executions.md)
One: GET /executions/{id} ($D/api-reference/executions/get_execution.md): id, agent_id, agent_version_id, batch_id, status (wait for "completed"), termination_reason, error_message, answered_by_voice_mail, conversation_duration (s), total_cost (cents), transcript (string "assistant: ..\nuser: .."), created_at, updated_at, cost_breakdown{llm,network,platform,synthesizer,transcriber} (cents), usage_breakdown, telephony_data{duration,to_number,from_number,recording_url,call_type,provider,hangup_by,hangup_reason,ring_duration,..}, transfer_call_data{provider_call_id,status,duration,cost,to_number,from_number,recording_url,hangup_by,hangup_reason,termination_reason}, summary, extracted_data, context_details, latency_data
latency_data ($D/concepts/call-latencies.md): stream_id, time_to_first_audio, region, transcriber{time_to_connect,turns[{turn,turn_latency[{sequence_id,audio_to_text_latency,text}]}]}, llm{time_to_connect,turns[{turn,time_to_first_token,time_to_last_token}]}, synthesizer{same as llm}
Debug: GET /executions/{id}/debug?include=execution,progression,logs ($D/api-reference/executions/get_execution_debug.md)
 execution (includes tool_call_logs; NO transcript, NO termination_reason)
 progression{call_start_at, turns[{sequence_id,turn_id,asr_end_to_user_end_ms,llm_start_to_asr_end_ms,llm_duration_ms,tts_start_to_llm_start_ms,tts_start_to_llm_end_ms,agent_speech_to_tts_start_ms,agent_speech_to_tts_first_audio_ms}], transcript[{kind:message|function_call|event, role, text, interrupted, asr_turn_id, tool_name, status, response_status_code, tool_latency_ms, label, ts, ts_ms}]}
 logs[{created_at,component,type,provider,data,latency (s),tool_name,..}]
Raw logs: GET /executions/{id}/log
