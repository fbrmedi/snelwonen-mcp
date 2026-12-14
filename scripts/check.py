#!/usr/bin/env python3
"""Validate the public guide. Pass --live to exercise the remote MCP server."""
import argparse
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = "https://app.snelwonen.nl/wp-json/snelwonen/v1/mcp"
TOOLS = {"search_listings", "get_listing", "list_cities_and_filters"}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def call(method, params, request_id):
    message = {"jsonrpc": "2.0", "method": method, "params": params}
    if request_id is not None:
        message["id"] = request_id
    request = Request(ENDPOINT, data=json.dumps(message).encode(), headers={
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "Mcp-Protocol-Version": "2025-06-18",
    })
    with urlopen(request, timeout=30) as response:
        payload = response.read(2_000_001)
        require(len(payload) <= 2_000_000, "Response exceeded the size bound")
        if request_id is None:
            require(response.status == 202, "Notification was not acknowledged")
            return None
    message = json.loads(payload)
    require("error" not in message and message.get("id") == request_id, "JSON-RPC request failed")
    return message["result"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    from check_plugins import main as check_plugins
    check_plugins()
    config = json.loads((ROOT / "examples/cursor.json").read_text())
    require(config["mcpServers"]["snelwonen"]["url"] == ENDPOINT, "Configuration URL differs")
    require(ENDPOINT in (ROOT / "CONNECT.md").read_text(), "Connection guide URL missing")
    require("raw.githubusercontent.com/fbrmedi/snelwonen-mcp/main/CONNECT.md" in
            (ROOT / "README.md").read_text(), "Copyable prompt missing")
    print("PASS connection guide and Cursor configuration")
    if args.live:
        init = call("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                    "clientInfo": {"name": "snelwonen-public-guide-check", "version": "1.0.0"}}, 1)
        require(init.get("protocolVersion") == "2025-06-18", "Unexpected protocol version")
        call("notifications/initialized", {}, None)
        tools = call("tools/list", {}, 2)
        require(TOOLS <= {tool["name"] for tool in tools["tools"]}, "Expected tools missing")
        search = call("tools/call", {"name": "search_listings", "arguments": {"limit": 1}}, 3)
        require(search.get("isError") is False, "Search tool returned an error")
        listings = search["structuredContent"]["listings"]
        require(len(listings) == 1, "Expected one listing")
        link = urlsplit(listings[0]["url"])
        require(link.scheme == "https" and link.hostname == "app.snelwonen.nl", "Unexpected listing host")
        require(parse_qs(link.query).get("utm_source") == ["mcp"], "Tracking parameter missing")
        require(not ({"geo_street", "geo_lat", "geo_long", "description", "imgpublic"} & listings[0].keys()),
                "Unexpected fields in listing")
        print("PASS live initialize, notification, tool discovery and search with tracked listing link")


if __name__ == "__main__":
    main()
