# Package verification

Checked on 14 December 2026.

- Python package checks passed for the OpenAI manifest, explicit anonymous auth,
  three-tool endpoint, five positive and three negative review scenarios,
  branded square icon, and both marketplace source paths.
- Claude Code's strict plugin and marketplace validation passed. Its directory
  profile still reports the publisher's outstanding license declaration.
- Codex 0.177.4 discovered and installed `snelwonen@snelwonen` through the local
  marketplace with the `plugins` feature enabled. A fresh Codex conversation used
  `list_cities_and_filters` and `search_listings` and returned a Utrecht studio
  with its original snelwonen.nl tracking parameters.
- The live Claude Code conversation could not run because the existing
  subscription reached its weekly usage limit. This run establishes package
  validation, while the earlier standalone MCP connection test remains separate.
- Live tool checks passed for filter discovery, capped rent, apartment/area
  filters with ascending rent, numeric detail lookup, empty results and three
  invalid-input errors. Public results contained the owned listing-page links.
- ChatGPT dashboard upload, domain challenge, review recording and review remain
  pending. The direct ChatGPT/mobile install and rendering flow requires provider
  UI acceptance after upload.

Validation commands are in the repository README. Tool schemas are discovered
from the live endpoint. Availability changes, so numeric IDs and listing details
are deliberately excluded from this record.

## License check, 23 December 2026

- The manifests declare MIT and each plugin directory carries the same `LICENSE`.
- Claude Code 2.1.311 strict validation and the Python package checks passed.
