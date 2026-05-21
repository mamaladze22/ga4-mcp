# GA4 MCP — Claude Code Context

This repo uses the [Google Analytics MCP server](https://github.com/googleanalytics/google-analytics-mcp) (`analytics-mcp`) to query GA4 data directly through Claude Code. There are no custom tools or Python scripts — everything goes through MCP.

## MCP Server

- **Binary**: `/usr/local/py-utils/bin/analytics-mcp`
- **Credentials**: `/home/codespace/.config/gcloud/application_default_credentials.json`
- **Project**: `ga4-mcp-test-2`

## If Credentials Expire

Run this and sign in with `mamaladze22@gmail.com`:

```bash
gcloud auth application-default login \
  --scopes https://www.googleapis.com/auth/analytics.readonly,https://www.googleapis.com/auth/cloud-platform \
  --client-id-file=~/ga4-oauth-client.json
```

The OAuth client JSON (`~/ga4-oauth-client.json`) lives in the home directory — never in the repo.

## Re-register MCP (if removed)

```bash
claude mcp add analytics-mcp \
  --env GOOGLE_APPLICATION_CREDENTIALS=/home/codespace/.config/gcloud/application_default_credentials.json \
  --env GOOGLE_PROJECT_ID=ga4-mcp-test-2 \
  -- /usr/local/py-utils/bin/analytics-mcp
```

## GA4 Accounts

- **SPublishing** (`accounts/118282403`) — sulakaurige, EduGe-G4, SulakauriRights, Books from FLIP, sulakauri-shop-app
- **Wii Design Studio** (`accounts/335799678`) — www.digitalshop.ge
- **practice account** (`accounts/338340603`) — wiidesign, digital shop, sulakauri test
- **Demo Account** (`accounts/54516992`) — GA4 Flood-It!, GA4 Google Merch Shop
