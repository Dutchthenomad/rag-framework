# Khoj Official Docs – Site Structure Reference

Source: https://docs.khoj.dev  
Generated: 2025-09-11T19:10:58Z  
Notes:
- This file maps each source URL to a relative archive path within Khoj/OFFICIAL-DOCS.
- The archive preserves site hierarchy (path segments map to folders and filenames).
- Root (/) maps to README.md.
- Category overview pages are included to preserve navigation context.

## URL to Local Path Mapping

- https://docs.khoj.dev → README.md

### Advanced (Self-Hosting)
- https://docs.khoj.dev/advanced/admin → advanced/admin.md
- https://docs.khoj.dev/advanced/authentication → advanced/authentication.md
- https://docs.khoj.dev/advanced/gcp-vertex → advanced/gcp-vertex.md
- https://docs.khoj.dev/advanced/litellm → advanced/litellm.md
- https://docs.khoj.dev/advanced/lmstudio → advanced/lmstudio.md
- https://docs.khoj.dev/advanced/ollama → advanced/ollama.md
- https://docs.khoj.dev/advanced/remote → advanced/remote.md
- https://docs.khoj.dev/advanced/support-multilingual-docs → advanced/support-multilingual-docs.md
- https://docs.khoj.dev/advanced/tailscale → advanced/tailscale.md
- https://docs.khoj.dev/advanced/use-openai-proxy → advanced/use-openai-proxy.md

### Categories
- https://docs.khoj.dev/category/advanced-self-hosting → category/advanced-self-hosting.md
- https://docs.khoj.dev/category/clients → category/clients.md
- https://docs.khoj.dev/category/contributing → category/contributing.md
- https://docs.khoj.dev/category/data-sources → category/data-sources.md
- https://docs.khoj.dev/category/features → category/features.md
- https://docs.khoj.dev/category/get-started → category/get-started.md
- https://docs.khoj.dev/category/miscellaneous → category/miscellaneous.md

### Clients
- https://docs.khoj.dev/clients/desktop → clients/desktop.md
- https://docs.khoj.dev/clients/emacs → clients/emacs.md
- https://docs.khoj.dev/clients/obsidian → clients/obsidian.md
- https://docs.khoj.dev/clients/web → clients/web.md
- https://docs.khoj.dev/clients/whatsapp → clients/whatsapp.md

### Contributing
- https://docs.khoj.dev/contributing/development → contributing/development.md

### Data Sources
- https://docs.khoj.dev/data-sources/github_integration → data-sources/github_integration.md
- https://docs.khoj.dev/data-sources/notion_integration → data-sources/notion_integration.md
- https://docs.khoj.dev/data-sources/share_your_data → data-sources/share_your_data.md

### Features
- https://docs.khoj.dev/features/agents → features/agents.md
- https://docs.khoj.dev/features/all-features → features/all-features.md
- https://docs.khoj.dev/features/automations → features/automations.md
- https://docs.khoj.dev/features/chat → features/chat.md
- https://docs.khoj.dev/features/code_execution → features/code_execution.md
- https://docs.khoj.dev/features/image_generation → features/image_generation.md
- https://docs.khoj.dev/features/keyboard_shortcuts → features/keyboard_shortcuts.md
- https://docs.khoj.dev/features/khoj_mini → features/khoj_mini.md
- https://docs.khoj.dev/features/online_search → features/online_search.md
- https://docs.khoj.dev/features/search → features/search.md
- https://docs.khoj.dev/features/share → features/share.md
- https://docs.khoj.dev/features/voice-chat → features/voice-chat.md

### Get Started
- https://docs.khoj.dev/get-started/setup → get-started/setup.md

### Miscellaneous
- https://docs.khoj.dev/miscellaneous/credits → miscellaneous/credits.md
- https://docs.khoj.dev/miscellaneous/performance → miscellaneous/performance.md
- https://docs.khoj.dev/miscellaneous/query-filters → miscellaneous/query-filters.md
- https://docs.khoj.dev/miscellaneous/telemetry → miscellaneous/telemetry.md

### Policies
- https://docs.khoj.dev/privacy → privacy.md

## Implementation Notes
- After scraping, each page’s top-level H1 will be preserved in the markdown content.
- Links will remain absolute in the first pass; a subsequent normalization pass can convert internal links to relative paths if desired.
- If Firecrawl omits navigational content due to onlyMainContent=true, category pages will still provide useful context.

## Next Steps
1) Scrape each URL to markdown using Firecrawl (onlyMainContent=true)
2) Save content to the mapped local path above
3) Generate README.md from root page and add archive metadata (timestamp, source, methodology)
4) Spot-check formatting and update internal links if necessary
