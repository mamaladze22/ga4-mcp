import json
import os
from google_auth_oauthlib.flow import Flow

SCOPES = [
    "https://www.googleapis.com/auth/analytics.readonly",
    "https://www.googleapis.com/auth/analytics",
    "https://www.googleapis.com/auth/cloud-platform",
]

CLIENT_SECRETS = "/workspaces/ga4-mcp/client_secret_465195758464-8f78vvqa44hjvlpib8f632ajqm2hto9l.apps.googleusercontent.com.json"
REDIRECT_URI = "https://opulent-yodel-x5jvqwxv5xw6267gp-8085.app.github.dev"
ADC_PATH = os.path.expanduser("~/.config/gcloud/application_default_credentials.json")

flow = Flow.from_client_secrets_file(CLIENT_SECRETS, scopes=SCOPES, redirect_uri=REDIRECT_URI)

auth_url, _ = flow.authorization_url(access_type="offline", prompt="consent")
print("\nOpen this URL in your browser:\n")
print(auth_url)
print("\nAfter signing in, paste the full redirect URL here:")
code_url = input("> ").strip()

if "code=" in code_url:
    from urllib.parse import urlparse, parse_qs
    parsed = urlparse(code_url)
    code = parse_qs(parsed.query)["code"][0]
else:
    code = code_url

flow.fetch_token(code=code)
creds = flow.credentials

os.makedirs(os.path.dirname(ADC_PATH), exist_ok=True)

adc = {
    "client_id": creds.client_id,
    "client_secret": creds.client_secret,
    "refresh_token": creds.refresh_token,
    "type": "authorized_user",
    "scopes": list(creds.scopes) if creds.scopes else SCOPES,
    "universe_domain": "googleapis.com",
}

with open(ADC_PATH, "w") as f:
    json.dump(adc, f, indent=2)

print(f"\nCredentials saved to {ADC_PATH}")
print("Scopes:", adc["scopes"])
