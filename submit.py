import json
import hmac
import hashlib
import datetime
import requests

SECRET = b"hello-there-from-b12"
URL = "https://b12.io/apply/submission"

payload = {
        "action_run_link": "https://github.com/Usool-Data-Science/b12Submission/actions/runs/21207657551",
    "email": "adeshinaibrahim10@gmail.com",
    "name": "Adeshina Ibrahim",
    "repository_link": "https://github.com/Usool-Data-Science",
    "resume_link": "https://flowcv.com/resume/26osdllupp",
    "timestamp": datetime.datetime.utcnow().isoformat(timespec="milliseconds") + "Z",
}

# Canonical JSON: sorted keys, compact separators
body = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")

# HMAC-SHA256 signature
digest = hmac.new(SECRET, body, hashlib.sha256).hexdigest()
headers = {
    "Content-Type": "application/json",
    "X-Signature-256": f"sha256={digest}",
}

response = requests.post(URL, data=body, headers=headers)
response.raise_for_status()

result = response.json()
print("Receipt:", result["receipt"])

