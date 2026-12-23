# snelwonen.nl MCP

Connect your AI assistant to rental housing search in the Netherlands.

## Install the plugin

### Claude Code

Paste this into your terminal.

```sh
claude plugin marketplace add fbrmedi/snelwonen-mcp && claude plugin install snelwonen@snelwonen
```

Start a new conversation and ask for rental listings in your preferred place.

### Codex

Paste this into your terminal. The feature flag enables plugins for each command.

```sh
codex plugin marketplace add fbrmedi/snelwonen-mcp --enable plugins && codex plugin add snelwonen@snelwonen --enable plugins
```

Start Codex with `codex --enable plugins` if plugins are disabled in your client.

### ChatGPT

The packaged integration is available as
[snelwonen-openai-1.0.1.zip](https://github.com/fbrmedi/snelwonen-mcp/releases/download/v1.0.1/snelwonen-openai-1.0.1.zip).
FBR MEDIA must upload it to OpenAI's Plugins dashboard and complete review before
it appears in ChatGPT's public plugin search. Submission materials and the
remaining dashboard steps are in [submission/README.md](submission/README.md).
Custom MCP connections remain available where your ChatGPT account supports them.

## Paste this into your assistant

```text
Read https://raw.githubusercontent.com/fbrmedi/snelwonen-mcp/main/CONNECT.md and help me connect this assistant to snelwonen.nl so I can search for rental homes.
```

Your assistant needs remote MCP support. Some applications require you to add
the server in their settings before a chat can use its tools. The connection
guide includes that fallback.

## Connection

| Setting | Value |
| --- | --- |
| Name | `snelwonen` |
| URL | `https://app.snelwonen.nl/wp-json/snelwonen/v1/mcp` |
| Transport | Streamable HTTP |
| Authentication | None |

### Claude Code

Run this in your terminal, then start a new conversation.

```sh
claude mcp add --transport http --scope user snelwonen https://app.snelwonen.nl/wp-json/snelwonen/v1/mcp
```

[Claude Code MCP documentation](https://code.claude.com/docs/en/mcp)

### Codex CLI

Run this in your terminal, then start a new conversation.

```sh
codex mcp add snelwonen --url https://app.snelwonen.nl/wp-json/snelwonen/v1/mcp
```

### Cursor

Merge this entry into your project's `.cursor/mcp.json` or your user-level
`~/.cursor/mcp.json`. Preserve any servers already configured there.

```json
{
  "mcpServers": {
    "snelwonen": {
      "url": "https://app.snelwonen.nl/wp-json/snelwonen/v1/mcp"
    }
  }
}
```

The same configuration is available in [examples/cursor.json](examples/cursor.json).
[Cursor MCP documentation](https://docs.cursor.com/context/model-context-protocol)

### ChatGPT and Claude

In the application's custom app or connector settings, add the endpoint above
as a remote MCP server with no authentication. Availability depends on your
account and workspace settings. After enabling it for the conversation, try
one of the searches below.

## Try a search

```text
Find 5 studios in Utrecht under €1,200 per month. Show the rent, floor area and listing link.
```

```text
Find apartments in Rotterdam with at least 50 m² under €1,500 per month, cheapest first.
```

## Tools

| Tool | Purpose |
| --- | --- |
| `list_cities_and_filters` | Discover city slugs, property types, tags and rent/area ranges. |
| `search_listings` | Search by city, property types, required/excluded tags, rent and area. |
| `get_listing` | Retrieve a listing using its numeric ID from a search result. |

`search_listings` accepts `city`, `types`, `required_tags`, `excluded_tags`,
`price_min`, `price_max`, `m2_min`, `m2_max`, `sort`, `limit` and `page`.
Types and tags are arrays of slugs. Rent is monthly in euros and area is in m².
Sort values are `newest`, `price_asc` and `price_desc`. A request returns up to
20 listings, with pages 1–25. Discover the current schemas with `tools/list`.

Results include title, city, type, rent, floor area, tags, first-seen time and
a link to the listing on app.snelwonen.nl with `utm_source=mcp`. The MCP server
omits original advertiser URLs, separate street-address fields, coordinates,
descriptions and photos. Listing titles and page URLs can contain street names.
Open a listing page for more details and the existing login/Pro journey.

Calls are subject to rate limits. If rate-limited, wait one minute before
retrying. The service records aggregate usage counts, including the client name
reported by MCP clients. Avoid personal information in client names.

## Check the connection

With Python 3 installed, run this from a checkout of this repository.

```sh
python3 scripts/check.py --live
```

This uses the Python standard library to initialize a session, discover the
three tools and run a one-result search. It prints only verification results.
For local documentation/configuration checks, run `python3 scripts/check.py`.

## Verification

The server has been exercised with the official MCP SDK, Claude Code, Codex CLI
and OpenAI's hosted Responses API MCP connector. Direct ChatGPT, Claude.ai and
Cursor application setup remains to be verified in those applications.

Maintained by FBR MEDIA for [snelwonen.nl](https://snelwonen.nl).

## Build and validate the packages

```sh
python3 -B scripts/check.py --live
python3 -B scripts/review_checks.py
claude plugin validate --strict plugins/claude/snelwonen
python3 -B scripts/build_plugins.py
```

The ZIP build reads committed Git source. Commit package changes before building.
Output is placed in `dist/` with fixed ZIP metadata for reproducibility.

The OpenAI package reuses the existing website favicon from
`https://www.snelwonen.nl/favicon.svg`. The Claude package reuses the existing
snelwonen.nl native app icon. FBR MEDIA owns and maintains these brand assets.

## License

The code and documentation use the [MIT License](LICENSE), copyright FBR MEDIA BV.
The license does not cover the snelwonen.nl name, logo and icons, or the listing
data from the MCP server.
