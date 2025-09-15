# Contributing: Development

Source: https://docs.khoj.dev/contributing/development  
Archived: 2025-09-11T21:13:07-04:00  
Method: Firecrawl (onlyMainContent=true, formats=["markdown"], waitFor=1200, removeBase64Images=true)

---

## Scraped Content

[Skip to main content](https://docs.khoj.dev/contributing/development/#__docusaurus_skipToContent_fallback)

On this page

Welcome to the development docs of Khoj! Thanks for your interest in being a contributor ❤️. Open source contributors are a corner-store of the Khoj community. We welcome all contributions, big or small.

To get started with contributing, check out the official GitHub docs on [contributing to an open-source project](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project).

Join the [Discord](https://discord.gg/WaxF3SkFPU) server and click the ✅ for the question "Are you interested in becoming a contributor?" in the `#welcome-and-rules` channel. This will give you access to the `#contributors` channel where you can ask questions and get help from other contributors.

If you're looking for a place to get started, check out the list of [Github Issues](https://github.com/khoj-ai/khoj/issues) with the tag `good first issue` to find issues that are good for first-time contributors.

## Local Server Installation [​](https://docs.khoj.dev/contributing/development/#local-server-installation "Direct link to Local Server Installation")

### Using Pip [​](https://docs.khoj.dev/contributing/development/#using-pip "Direct link to Using Pip")

#### 1. Khoj Installation [​](https://docs.khoj.dev/contributing/development/#1-khoj-installation "Direct link to 1. Khoj Installation")

- MacOS
- Windows
- Linux

```codeBlockLines_e6Vv
# Get Khoj Code
git clone https://github.com/khoj-ai/khoj && cd khoj

# Create, Activate Virtual Environment
python3 -m venv .venv && source .venv/bin/activate

# For MacOS or zsh users run this
uv sync --all-extras
```

#### 2. Postgres Installation & Setup [​](https://docs.khoj.dev/contributing/development/#2-postgres-installation--setup "Direct link to 2. Postgres Installation & Setup")

Khoj uses the `pgvector` package to store embeddings of your index in a Postgres database. To use this, you need to have Postgres installed.

- MacOS
- Windows
- Linux
- From Source

Install [Postgres.app](https://postgresapp.com/). This comes pre-installed with `pgvector` and relevant dependencies.

##### Create the Khoj database [​](https://docs.khoj.dev/contributing/development/#create-the-khoj-database "Direct link to Create the Khoj database")

Make sure to update your environment variables to match your Postgres configuration if you're using a different name. The default values should work for most people. When prompted for a password, you can use the default password `postgres`, or configure it to your preference. Make sure to set the environment variable `POSTGRES_PASSWORD` to the same value as the password you set here.

- MacOS
- Windows
- Linux

```codeBlockLines_e6Vv
createdb khoj -U postgres --password
```

#### 3. Build the front-end assets [​](https://docs.khoj.dev/contributing/development/#3-build-the-front-end-assets "Direct link to 3. Build the front-end assets")

```codeBlockLines_e6Vv
cd src/interface/web/
yarn install
yarn export
```

You can optionally use `yarn dev` to start a development server for the front-end which will be available at [http://localhost:3000](http://localhost:3000/). This is especially useful if you're making changes to the front-end code, but not necessary for running Khoj. Note that streaming does not work on the dev server due to how it is handled with SSR in Next.js.

Always run `yarn export` to test your front-end changes on [http://localhost:42110](http://localhost:42110/) before creating a PR.

#### 4. Run [​](https://docs.khoj.dev/contributing/development/#4-run "Direct link to 4. Run")

1. Start Khoj

```codeBlockLines_e6Vv
khoj -vv
```

2. Configure Khoj
   - Via the Desktop application: Add files, directories to index using the settings page of your desktop application. Click "Save" to immediately trigger indexing.

Note: Wait after configuration for khoj to Load ML model, generate embeddings and expose API to query notes, images, documents etc specified in config YAML

#### Windows Installation Notes [​](https://docs.khoj.dev/contributing/development/#windows-installation-notes "Direct link to Windows Installation Notes")

1. Command `khoj` Not Recognized
   - Try reactivating the virtual environment and rerunning the `khoj` command.
   - If it still doesn't work repeat the installation process.
2. Python Package Missing
   - Use `uv add xxx` and try running the `khoj` command.
3. Command `createdb` Not Recognized
   - make sure path to postgres binaries is included in environment variables. It usually looks something like

```codeBlockLines_e6Vv
C:\Program Files\PostgreSQL\16\bin
```

4. Connection Refused on port xxxx
   - Locate the `pg_hba.conf` file in the location where postgres was installed.
   - Edit the file to have **trust** as the method for user postgres, local, and host connections.
   - Below is an example:

```codeBlockLines_e6Vv
host    all             postgres        127.0.0.1/32            trust
# "local" is for Unix domain socket connections only
local   all             all                                     trust
# IPv4 local connections:
host    all             all             127.0.0.1/32            trust
# IPv6 local connections:
host    all             all             ::1/128                 trust
```

4. Errors with installing pgvector
   - Reinstall Visual Studio 2022 Build Tools with:
     1. desktop development with c++ selected in workloads
     2. MSVC (C++ Build Tools), Windows 10/11 SDK, and C++/CLI support for build tools selected in individual components.
   - Open the x64 Native Tools Command Prompt as an Administrator
   - Follow the pgvector windows installation [instructions](https://github.com/pgvector/pgvector?tab=readme-ov-file#windows) in this command prompt.

### Using Docker [​](https://docs.khoj.dev/contributing/development/#using-docker "Direct link to Using Docker")

Make sure you install the latest version of [Docker](https://docs.docker.com/get-docker/) and [Docker Compose](https://docs.docker.com/compose/install/).

#### 1. Clone [​](https://docs.khoj.dev/contributing/development/#1-clone "Direct link to 1. Clone")

```codeBlockLines_e6Vv
git clone https://github.com/khoj-ai/khoj && cd khoj
```

#### 2. Configure [​](https://docs.khoj.dev/contributing/development/#2-configure "Direct link to 2. Configure")

1. Update [docker-compose.yml](https://github.com/khoj-ai/khoj/blob/master/docker-compose.yml) to use relevant environment variables.
2. Comment out the `image` line and uncomment the `build` line in the `server` service

#### 3. Run [​](https://docs.khoj.dev/contributing/development/#3-run "Direct link to 3. Run")

This will start the Khoj server, and the database.

```codeBlockLines_e6Vv
docker-compose up -d
```

#### 4. Upgrade [​](https://docs.khoj.dev/contributing/development/#4-upgrade "Direct link to 4. Upgrade")

If you've made changes to the codebase, you'll need to rebuild the Docker image before running the container again.

```codeBlockLines_e6Vv
docker-compose build --no-cache
```

## Update clients [​](https://docs.khoj.dev/contributing/development/#update-clients "Direct link to Update clients")

In whichever clients you're using for testing, you'll need to update the server URL to point to your local server. By default, the local server URL should be `http://127.0.0.1:42110`.

## Validate [​](https://docs.khoj.dev/contributing/development/#validate "Direct link to Validate")

### Before Making Changes [​](https://docs.khoj.dev/contributing/development/#before-making-changes "Direct link to Before Making Changes")

1. Install Khoj. Setup Git Hooks for Validation

```codeBlockLines_e6Vv
./scripts/dev_setup.sh
```

- Installs the khoj server and web app by default. Use the `--full` flag to install the Khoj Desktop and Obsidian client apps as well.
- Git hooks format code, check types automatically on every commit and push respectively.
- Note 1: If [pre-commit](https://pre-commit.com/#intro) didn't already get installed, [install it](https://pre-commit.com/#install) via `pip install pre-commit`
- Note 2: To run the pre-commit changes manually, use `pre-commit run --hook-stage manual --all` before creating PR

### Before Creating PR [​](https://docs.khoj.dev/contributing/development/#before-creating-pr "Direct link to Before Creating PR")

Note

You should be in an active virtual environment for Khoj in order to run the unit tests and linter. The `dev_setup.sh` script wil automatically create and activate it for you.

1. Ensure that you have a [Github Issue](https://github.com/khoj-ai/khoj/issues) that can be linked to the PR. If not, create one. Make sure you've tagged one of the maintainers to the issue. This will ensure that the maintainers are notified of the PR and can review it. It's best discuss the code design on an existing issue or Discord thread before creating a PR. This helps get your PR merged faster.
2. Run unit tests.

```codeBlockLines_e6Vv
pytest
```

3. Run the linter.

```codeBlockLines_e6Vv
mypy
```

4. Think about how to add unit tests to verify the functionality you're adding in the PR. If you're not sure how to do this, ask for help in the Github issue or on Discord's `#contributors` channel.

### After Creating PR [​](https://docs.khoj.dev/contributing/development/#after-creating-pr "Direct link to After Creating PR")

1. Automated [validation workflows](https://github.com/khoj-ai/khoj/tree/master/.github/workflows) should run for every PR. Tag one of the maintainers in the PR to trigger it.

## Obsidian Plugin Development [​](https://docs.khoj.dev/contributing/development/#obsidian-plugin-development "Direct link to Obsidian Plugin Development")

### Plugin development setup [​](https://docs.khoj.dev/contributing/development/#plugin-development-setup "Direct link to Plugin development setup")

The core code for the Obsidian plugin is under `src/interface/obsidian`. The file `main.ts` is a good place to start.

1. In your CLI, go to the directory `src/interface/obsidian` in the Khoj repository.
2. Run `yarn install` to install the dependencies.
3. Run `yarn dev` to start the development server. This will continually rebuild the plugin as you make changes to the code.
   - Your code changes will be outputted to a file called `main.js` in the `obsidian` directory.

### Loading your development plugin in Obsidian [​](https://docs.khoj.dev/contributing/development/#loading-your-development-plugin-in-obsidian "Direct link to Loading your development plugin in Obsidian")

1. Make sure you have the Khoj plugin installed in Obsidian. [See the plugin page](https://publish.obsidian.md/hub/02+-+Community+Expansions/02.05+All+Community+Expansions/Plugins/khoj).
2. Open Obsidian and go to your settings (gear icon in the bottom left corner)
3. Click on 'Community Plugins' in the left panel
4. Next to the 'Installed Plugins' heading, click on the folder icon to open the folder with the plugin's source code.
5. Open the `khoj` folder in the file explorer that opens. You'll see a file called `main.js` in this folder. To test your changes, replace this file with the `main.js` file that was generated by the development server in the previous section.

## Create Khoj Release (Only for Maintainers) [​](https://docs.khoj.dev/contributing/development/#create-khoj-release-only-for-maintainers "Direct link to Create Khoj Release (Only for Maintainers)")

Follow the steps below to [release](https://github.com/khoj-ai/khoj/releases/) Khoj. This will create a stable release of Khoj on [Pypi](https://pypi.org/project/khoj/), [Melpa](https://stable.melpa.org/#%252Fkhoj) and [Obsidian](https://obsidian.md/plugins?id%253Dkhoj). It will also create desktop apps of Khoj and attach them to the latest release.

1. Create and tag release commit by running the bump_version script. The release commit sets version number in required metadata files.

```codeBlockLines_e6Vv
./scripts/bump_version.sh -c "<release_version>"
```

2. Push commit and then the tag to trigger the release workflow to create Release with auto generated release notes.

```codeBlockLines_e6Vv
git push origin master  # push release commit to khoj repository
git push origin <release_version>  # push release tag to khoj repository
```

3. [Optional] Update the Release Notes to highlight new features, fixes and updates

## Architecture [​](https://docs.khoj.dev/contributing/development/#architecture "Direct link to Architecture")

![](https://docs.khoj.dev/assets/images/khoj_architecture-fd0faee5044cfcf666ac5c84097659ba.png)

## Visualize Codebase [​](https://docs.khoj.dev/contributing/development/#visualize-codebase "Direct link to Visualize Codebase")

_[Interactive Visualization](https://mango-dune-07a8b7110.1.azurestaticapps.net/?repo=khoj-ai%2Fkhoj)_

![](https://docs.khoj.dev/assets/images/khoj_codebase_visualization_0.2.1-a14d8335bf139169844297602fe6f6b5.png)

## Visualize Khoj Obsidian Plugin Codebase [​](https://docs.khoj.dev/contributing/development/#visualize-khoj-obsidian-plugin-codebase "Direct link to Visualize Khoj Obsidian Plugin Codebase")

![](https://docs.khoj.dev/assets/images/khoj_obsidian_codebase_visualization_0.2.1-489e0abc00652cd223722456571eea50.png)

- [Local Server Installation](https://docs.khoj.dev/contributing/development/#local-server-installation)
  - [Using Pip](https://docs.khoj.dev/contributing/development/#using-pip)
  - [Using Docker](https://docs.khoj.dev/contributing/development/#using-docker)
- [Update clients](https://docs.khoj.dev/contributing/development/#update-clients)
- [Validate](https://docs.khoj.dev/contributing/development/#validate)
  - [Before Making Changes](https://docs.khoj.dev/contributing/development/#before-making-changes)
  - [Before Creating PR](https://docs.khoj.dev/contributing/development/#before-creating-pr)
  - [After Creating PR](https://docs.khoj.dev/contributing/development/#after-creating-pr)
- [Obsidian Plugin Development](https://docs.khoj.dev/contributing/development/#obsidian-plugin-development)
  - [Plugin development setup](https://docs.khoj.dev/contributing/development/#plugin-development-setup)
  - [Loading your development plugin in Obsidian](https://docs.khoj.dev/contributing/development/#loading-your-development-plugin-in-obsidian)
- [Create Khoj Release (Only for Maintainers)](https://docs.khoj.dev/contributing/development/#create-khoj-release-only-for-maintainers)
- [Architecture](https://docs.khoj.dev/contributing/development/#architecture)
- [Visualize Codebase](https://docs.khoj.dev/contributing/development/#visualize-codebase)
- [Visualize Khoj Obsidian Plugin Codebase](https://docs.khoj.dev/contributing/development/#visualize-khoj-obsidian-plugin-codebase)
