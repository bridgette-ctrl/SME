# Amplitude Paying Members Query

Query Amplitude to find out how many paying members visited the site over the last 7 days.

## Setup

```bash
pip install requests
```

## Usage

```bash
export AMPLITUDE_API_KEY="your-api-key"
export AMPLITUDE_SECRET_KEY="your-secret-key"
python3 amplitude_paying_members.py
```

Or pass credentials directly:

```bash
python3 amplitude_paying_members.py --api-key YOUR_KEY --secret-key YOUR_SECRET
```

To query a different time range:

```bash
python3 amplitude_paying_members.py --days 14
```

## Configuration

Edit `amplitude_paying_members.py` and adjust the user property filter to match your Amplitude taxonomy:

- `user_property_name` — the user property that identifies paying members (e.g., `is_paying`, `plan_type`, `subscription_status`)
- `user_property_value` — the value that indicates a paying member (e.g., `true`, `pro`, `active`)

## How It Works

The script uses the [Amplitude Event Segmentation API](https://www.docs.developers.amplitude.com/analytics/apis/dashboard-rest-api/#event-segmentation) to count unique active users filtered by a user property that identifies paying members. It returns daily unique counts for the specified period.

## Notion MCP Integration

This repo includes a `.mcp.json` that registers Notion's hosted MCP server so Claude Code (and other MCP clients) can read from and write to your Notion workspace.

### Enable in Claude Code

When Claude Code starts in this directory, it will detect `.mcp.json` and prompt you to approve the `notion` server. On first use you'll be sent through Notion's OAuth flow in your browser to grant access to specific pages/databases.

If the server doesn't show up automatically, run:

```bash
claude mcp list
```

and confirm `notion` is listed. To trigger auth manually:

```bash
/mcp
```

inside Claude Code, then select `notion` and authenticate.

### Server Details

- **Transport:** HTTP (remote)
- **URL:** `https://mcp.notion.com/mcp`
- **Auth:** OAuth (handled by the client; no token to manage in this repo)

See the [Notion MCP docs](https://developers.notion.com/docs/mcp) for the full tool list (search, query database, create page, append blocks, etc.).
