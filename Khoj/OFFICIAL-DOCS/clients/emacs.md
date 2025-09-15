# Clients: Emacs

Source: https://docs.khoj.dev/clients/emacs  
Archived: 2025-09-11T20:28:16-04:00  
Method: Firecrawl (onlyMainContent=true, formats=["markdown"], waitFor=1200, removeBase64Images=true)

---

## Scraped Content

[Skip to main content](https://docs.khoj.dev/clients/emacs/#__docusaurus_skipToContent_fallback)

On this page

![Melpa Stable Badge](https://stable.melpa.org/packages/khoj-badge.svg)![Melpa Badge](https://melpa.org/packages/khoj-badge.svg)![Build Badge](https://github.com/khoj-ai/khoj/actions/workflows/build_khoj_el.yml/badge.svg)![Test Badge](https://github.com/khoj-ai/khoj/actions/workflows/test_khoj_el.yml/badge.svg)

> Query your Second Brain from Emacs

## Features [​](https://docs.khoj.dev/clients/emacs/#features "Direct link to Features")

- **Chat**
  - **Faster answers**: Find answers quickly, from your private notes or the public internet
  - **Assisted creativity**: Smoothly weave across retrieving answers and generating content
  - **Iterative discovery**: Iteratively explore and re-discover your notes
- **Search**
  - **Natural**: Advanced natural language understanding using Transformer based ML Models
  - **Incremental**: Incremental search for a fast, search-as-you-type experience

## Interface [​](https://docs.khoj.dev/clients/emacs/#interface "Direct link to Interface")

| Search | Chat |
| --- | --- |
| ![khoj search on emacs](https://docs.khoj.dev/assets/images/khoj_search_on_emacs-00036f435d6073d55662cf972763bce6.png) | ![khoj chat on emacs](https://docs.khoj.dev/assets/images/khoj_chat_on_emacs-9b0f77a0a1cc4135d4ea69bb7c8ce570.png) |

## Setup [​](https://docs.khoj.dev/clients/emacs/#setup "Direct link to Setup")

Self Hosting

If you are self-hosting the Khoj server modify the install steps below:

- Set `khoj-server-url` to your Khoj server URL. By default, use `http://127.0.0.1:42110`.
- Do not set `khoj-api-key` if your Khoj server runs in anonymous mode. For example, `khoj --anonymous-mode`

1. Generate an API key on the [Khoj Web App](https://app.khoj.dev/settings#clients)
2. Add below snippet to your Emacs config file, usually at `~/.emacs.d/init.el`

#### **Direct Install** [​](https://docs.khoj.dev/clients/emacs/#direct-install "Direct link to direct-install")

_Khoj will index your org-agenda files, by default_

```codeBlockLines_e6Vv
;; Install Khoj.el
M-x package-install khoj

; Set your Khoj API key
(setq khoj-api-key "YOUR_KHOJ_CLOUD_API_KEY")
(setq khoj-server-url "https://app.khoj.dev")
```

#### **Minimal Install** [​](https://docs.khoj.dev/clients/emacs/#minimal-install "Direct link to minimal-install")

_Khoj will index your org-agenda files, by default_

```codeBlockLines_e6Vv
;; Install Khoj client from MELPA Stable
(use-package khoj
  :ensure t
  :pin melpa-stable
  :bind ("C-c s" . 'khoj)
  :config (setq khoj-api-key "YOUR_KHOJ_CLOUD_API_KEY"
                khoj-server-url "https://app.khoj.dev"))
```

#### **Standard Install** [​](https://docs.khoj.dev/clients/emacs/#standard-install "Direct link to standard-install")

_Configures the specified org files, directories to be indexed by Khoj_

```codeBlockLines_e6Vv
;; Install Khoj client from MELPA Stable
(use-package khoj
  :ensure t
  :pin melpa-stable
  :bind ("C-c s" . 'khoj)
  :config (setq khoj-api-key "YOUR_KHOJ_CLOUD_API_KEY"
                khoj-server-url "https://app.khoj.dev"
                khoj-index-directories '("~/docs/org-roam" "~/docs/notes")
                khoj-index-files '("~/docs/todo.org" "~/docs/work.org")))
```

#### **Straight.el** [​](https://docs.khoj.dev/clients/emacs/#straightel "Direct link to straightel")

_Configures the specified org files, directories to be indexed by Khoj_

```codeBlockLines_e6Vv
;; Install Khoj client using Straight.el
(use-package khoj
  :after org
  :straight (khoj :type git :host github :repo "khoj-ai/khoj" :files (:defaults "src/interface/emacs/khoj.el"))
  :bind ("C-c s" . 'khoj)
  :config (setq khoj-api-key "YOUR_KHOJ_CLOUD_API_KEY"
                khoj-server-url "https://app.khoj.dev"
                khoj-org-directories '("~/docs/org-roam" "~/docs/notes")
                khoj-org-files '("~/docs/todo.org" "~/docs/work.org")))
```

## Use [​](https://docs.khoj.dev/clients/emacs/#use "Direct link to Use")

### Search [​](https://docs.khoj.dev/clients/emacs/#search "Direct link to Search")

See [Khoj Search](https://docs.khoj.dev/features/search) for details

1. Hit `C-c s s` (or `M-x khoj RET s`) to open khoj search
2. Enter your query in natural language

E.g. _"What is the meaning of life?"_, _"My life goals for 2023"_

### Chat [​](https://docs.khoj.dev/clients/emacs/#chat "Direct link to Chat")

See [Khoj Chat](https://docs.khoj.dev/features/chat) for details

1. Hit `C-c s c` (or `M-x khoj RET c`) to open khoj chat
2. Ask questions in a natural, conversational style

E.g. _"When did I file my taxes last year?"_

### Find Similar Entries [​](https://docs.khoj.dev/clients/emacs/#find-similar-entries "Direct link to Find Similar Entries")

This feature finds entries similar to the one you are currently on.

1. Move cursor to the org-mode entry, markdown section or text paragraph you want to find similar entries for
2. Hit `C-c s f` (or `M-x khoj RET f`) to find similar entries

### Advanced Usage [​](https://docs.khoj.dev/clients/emacs/#advanced-usage "Direct link to Advanced Usage")

- Add [query filters](https://docs.khoj.dev/miscellaneous/query-filters) during search to narrow down results further  
  e.g. `What is the meaning of life? -"god" +"none" dt>"last week"`

- Use `C-c C-o 2` to open the current result at cursor in its source org file  
  - This calls `M-x org-open-at-point` on the current entry and opens the second link in the entry.
  - The second link is the entries [org-id](https://orgmode.org/manual/Handling-Links.html#FOOT28), if set, or the heading text.  
    The first link is the line number of the entry in the source file. This link is less robust to file changes.
  - Note: If you have [speed keys](https://orgmode.org/manual/Speed-Keys.html) enabled, `o 2` will also work

### Khoj Menu [​](https://docs.khoj.dev/clients/emacs/#khoj-menu "Direct link to Khoj Menu")

![](https://docs.khoj.dev/assets/images/khoj_emacs_menu-54c1a2b19509d9b3f299a0a19387f7a9.png)  
Hit `C-c s` (or `M-x khoj`) to open the khoj menu above. Then:

- Hit `t` until you preferred content type is selected in the khoj menu  
  `Content Type` specifies the content to perform `Search`, `Update` or `Find Similar` actions on
- Hit `n` twice and then enter number of results you want to see  
  `Results Count` is used by the `Search` and `Find Similar` actions
- Hit `-f u` to `force` update the khoj content index  
  The `Force Update` switch is only used by the `Update` action

## Upgrade [​](https://docs.khoj.dev/clients/emacs/#upgrade "Direct link to Upgrade")

Use your Emacs package manager to upgrade `khoj.el`

#### **With MELPA** [​](https://docs.khoj.dev/clients/emacs/#with-melpa "Direct link to with-melpa")

1. Run `M-x package-refresh-content`
2. Run `M-x package-reinstall khoj`

#### **With Straight.el** [​](https://docs.khoj.dev/clients/emacs/#with-straightel "Direct link to with-straightel")

- Run `M-x straight-pull-package khoj`

- [Features](https://docs.khoj.dev/clients/emacs/#features)
- [Interface](https://docs.khoj.dev/clients/emacs/#interface)
- [Setup](https://docs.khoj.dev/clients/emacs/#setup)
- [Use](https://docs.khoj.dev/clients/emacs/#use)
  - [Search](https://docs.khoj.dev/clients/emacs/#search)
  - [Chat](https://docs.khoj.dev/clients/emacs/#chat)
  - [Find Similar Entries](https://docs.khoj.dev/clients/emacs/#find-similar-entries)
  - [Advanced Usage](https://docs.khoj.dev/clients/emacs/#advanced-usage)
  - [Khoj Menu](https://docs.khoj.dev/clients/emacs/#khoj-menu)
- [Upgrade](https://docs.khoj.dev/clients/emacs/#upgrade)

Chatwoot

We are away at the moment

We will be back as soon as possible

Start Conversation

[![Chatwoot](https://app.chatwoot.com/brand-assets/logo_thumbnail.svg)Powered by Chatwoot](https://www.chatwoot.com/?utm_source=docs.khoj.dev&utm_medium=widget&utm_campaign=branding)
