# GA4 MCP

Google Analytics 4 via the [Google Analytics MCP server](https://github.com/googleanalytics/google-analytics-mcp) in Claude Code.

## Setup

### 1. Install the MCP server

```bash
pipx install analytics-mcp
```

### 2. Authenticate

```bash
gcloud auth application-default login \
  --scopes https://www.googleapis.com/auth/analytics.readonly,https://www.googleapis.com/auth/cloud-platform \
  --client-id-file=~/ga4-oauth-client.json
```

### 3. Register the MCP server in Claude Code

```bash
claude mcp add analytics-mcp \
  --env GOOGLE_APPLICATION_CREDENTIALS=/home/codespace/.config/gcloud/application_default_credentials.json \
  --env GOOGLE_PROJECT_ID=ga4-mcp-test-2 \
  -- /usr/local/py-utils/bin/analytics-mcp
```

### 4. Re-authenticate when credentials expire

```bash
gcloud auth application-default login \
  --scopes https://www.googleapis.com/auth/analytics.readonly,https://www.googleapis.com/auth/cloud-platform \
  --client-id-file=~/ga4-oauth-client.json
```

## Available MCP Tools

| Tool | Description |
|------|-------------|
| `get_account_summaries` | List all GA4 accounts and properties |
| `get_property_details` | Details about a specific property |
| `run_report` | Run a GA4 data report |
| `run_funnel_report` | Run a funnel report |
| `run_realtime_report` | Real-time data |
| `get_custom_dimensions_and_metrics` | Custom dimensions/metrics for a property |
| `list_google_ads_links` | Linked Google Ads accounts |

## Google Cloud Project

- **Project ID**: `ga4-mcp-test-2`
- **APIs enabled**: Analytics Admin API, Analytics Data API
