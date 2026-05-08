# GA4 MCP Setup History
Date: 2026-05-08

## What Was Installed
- `analytics-mcp` (v0.4.0) via pipx — Google Analytics MCP server
- `google-cloud-sdk` — installed to `/workspaces/ga4-mcp/google-cloud-sdk/`
- `google-auth-oauthlib` — Python library for OAuth flow

## Google Cloud Project
- **Project ID**: `ga4-mcp-test-2`
- **Project Name**: GA4 MCP Test 2
- **APIs enabled**: Analytics Admin API, Analytics Data API

## OAuth Setup
- **OAuth client type**: Web Application
- **Client name**: Desktop client 1 (later a web app client was created)
- **Client secret file (desktop)**: `client_secret_465195758464-t8sb2cf080b5qootjdsdi2a6rshqu7h7.apps.googleusercontent.com.json`
- **Client secret file (web app)**: `client_secret_465195758464-8f78vvqa44hjvlpib8f632ajqm2hto9l.apps.googleusercontent.com.json`
- **Redirect URI used**: `https://opulent-yodel-x5jvqwxv5xw6267gp-8085.app.github.dev`
- **Test user added**: `mamaladze22@gmail.com`

## Credentials
- **Application Default Credentials**: `/home/codespace/.config/gcloud/application_default_credentials.json`
- **Type**: authorized_user (user credentials, not service account)
- **Scopes granted**:
  - `https://www.googleapis.com/auth/analytics.readonly`
  - `https://www.googleapis.com/auth/analytics`
  - `https://www.googleapis.com/auth/cloud-platform`

## Service Account (created but not used)
- **Name**: `ga4-mcp-sa@ga4-mcp-test-2.iam.gserviceaccount.com`
- **Key file**: `/workspaces/ga4-mcp/ga4-mcp-sa-key.json`
- Note: GA4 UI doesn't support adding service account emails directly. Switched to user credentials instead.

## Auth Script
- **File**: `/workspaces/ga4-mcp/auth.py`
- Used for OAuth flow via codespace port forwarding (port 8085)
- Re-run this if credentials expire

## Claude Code MCP Configuration
- **Global settings**: `/home/codespace/.claude/settings.json`
- **Project settings**: `/workspaces/ga4-mcp/.claude/settings.json`
- **Claude config (where MCP was actually registered)**: `/home/codespace/.claude.json`
- MCP server registered with: `claude mcp add analytics-mcp --env ... -- /usr/local/py-utils/bin/analytics-mcp`

### MCP Server Config
```json
{
  "command": "/usr/local/py-utils/bin/analytics-mcp",
  "env": {
    "GOOGLE_APPLICATION_CREDENTIALS": "/home/codespace/.config/gcloud/application_default_credentials.json",
    "GOOGLE_PROJECT_ID": "ga4-mcp-test-2"
  }
}
```

## GA4 Accounts Connected
- **SPublishing** (accounts/118282403)
  - sulakaurige — properties/231897578
  - გრიფირებული (გუგლის) — properties/317253308
  - EduGe-G4 — properties/403183857
  - SulakauriRights - GA4 — properties/443077659
  - Books from FLIP — properties/457898746
  - sulakauri-shop-app — properties/469471662
- **Wii Design Studio - Group 105** (accounts/335799678)
  - www.digitalshop.ge — properties/466407432
- **practice account** (accounts/338340603)
  - wiidesign — properties/469490822
  - digital shop — properties/471369461
  - sulakauri test — properties/472484758
- **Demo Account** (accounts/54516992)
  - GA4 - Flood-It! — properties/153293282
  - GA4 - Google Merch Shop — properties/213025502

## If Credentials Expire (Re-auth Steps)
1. Kill port 8085: `fuser -k 8085/tcp`
2. Run: `python3 /workspaces/ga4-mcp/auth.py`
3. Open the URL in browser, sign in, copy redirect URL, paste back
4. Credentials saved to `/home/codespace/.config/gcloud/application_default_credentials.json`

## Available MCP Tools
- `get_account_summaries` — list all GA4 accounts and properties
- `get_property_details` — details about a specific property
- `run_report` — run a GA4 data report
- `run_funnel_report` — run a funnel report
- `run_realtime_report` — real-time data
- `get_custom_dimensions_and_metrics` — custom dimensions/metrics for a property
- `list_google_ads_links` — linked Google Ads accounts
