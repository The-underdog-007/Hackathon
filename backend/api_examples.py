"""Copyable client examples; this is not imported by the API."""

PYTHON_REQUESTS = '''
import requests
payload = {"system_prompt": "You are a helpful assistant.", "user_prompt": "How do I reset my password?", "assistant_response": "Use the reset page."}
response = requests.post("http://localhost:8000/audit", json=payload, timeout=60)
response.raise_for_status()
audit = response.json()
print(audit["ai_readiness_score"], audit["overall_risk"])
'''

JAVASCRIPT_FETCH = '''
const response = await fetch("http://localhost:8000/audit", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ system_prompt: "You are a helpful assistant.", user_prompt: "How do I reset my password?", assistant_response: "Use the reset page." }) });
if (!response.ok) throw new Error((await response.json()).detail);
const audit = await response.json();
console.log(audit.ai_readiness_score, audit.checks);
'''

AXIOS = '''
import axios from "axios";
const { data: audit } = await axios.post("http://localhost:8000/audit", { system_prompt: "You are a helpful assistant.", user_prompt: "How do I reset my password?", assistant_response: "Use the reset page." });
console.log(audit.ai_readiness_score, audit.improved_prompt);
'''
