# Directory submission

## OpenAI upload

Download `snelwonen-openai-1.0.1.zip` from this repository's GitHub release and
upload it in the Plugins dashboard. The ZIP uses OpenAI's supported Codex
compatibility format, with `.codex-plugin/plugin.json`, `.mcp.json`, an existing
snelwonen.nl icon and review cases. The remote connection explicitly declares
anonymous access with `extensions.com.openai.auth.type` set to `none`.

1. Open https://platform.openai.com/plugins under the intended verified FBR MEDIA publishing identity.
2. Choose **Upload new or existing plugin** and upload the OpenAI ZIP.
3. Connect the packaged MCP endpoint and complete the domain challenge. Supply the portal's exact token to APP for publication at its specified HTTPS challenge URL.
4. Review the discovered tools and automated package findings.
5. Record a walkthrough of the five positive and three negative scenarios in `test-cases.json` and enter its accessible URL in the review form.
6. Confirm the applicable policy attestations and submit for review. These attestations require the publishing account owner.
7. After approval, choose **Publish plugin**.

The repository provides the package and test scenarios. Dashboard upload,
identity verification, domain verification, recording and directory approval
have yet to be completed. A GitHub release distributes the files to users.
The OpenAI directory controls discovery in ChatGPT's plugin search.

## Review evidence

Run `python3 scripts/review_checks.py` from a checkout for live tool-level
coverage of filter discovery, capped rent, apartment/area ordering, detail lookup,
empty results and invalid input handling. The script prints outcomes without
persisting listing content. Reviewers should also exercise the prompts through
ChatGPT on web and mobile to check the assistant's replies.

Review the linked website's account/subscription journey against the current
commerce requirements before attesting. Verify that the existing privacy policy
covers MCP requests, client-name counts, rate-limit address hashes and retention.
FBR MEDIA's publisher verification and any listing-content permissions require
the owner's confirmation. These checks are recorded as pending.

## Claude

The Git marketplace distributes `plugins/claude/snelwonen` for Claude Code.
Anthropic's directory is a separate submission. Its validator requires a license
declaration. The plugin manifest declares MIT, and [LICENSE](../LICENSE) holds the
terms. The license excludes the snelwonen.nl name, logo and icons, and the listing
data from the MCP server. The plugin reuses the existing snelwonen.nl native-app
icon, copied unchanged from the owned SW APP source.

The 1.0.1 release files were built before the license was added.

## References

- https://developers.openai.com/plugins/build/plugins
- https://developers.openai.com/plugins/deploy/submission
- https://developers.openai.com/plugins/plugin-guidelines
- https://code.claude.com/docs/en/plugins-reference
- https://code.claude.com/docs/en/plugins/marketplace-reference
