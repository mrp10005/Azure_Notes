# SharePoint for Azure AI - Demo Setup

This folder builds the indexed SharePoint knowledge path from the video. One Python script creates four objects in Azure AI Search: a data source pointed at your SharePoint library, a skillset with chunking and embeddings, an index with a citation-ready schema, and an indexer to tie the pipeline together. When the indexer finishes, your SharePoint documents are searchable, vectorized, and every chunk carries the url, title, and filepath fields an agent needs for clickable citations.

## Prerequisites

Have these in place before you run anything:

- An Azure subscription.
- An Azure AI Search service, Basic tier or higher. The free tier does not support this indexer.
- A Microsoft Foundry resource with a `text-embedding-3-large` deployment.
- A SharePoint site with a document library and a few documents in it.
- An Entra app registration with Microsoft Graph application permissions `Files.Read.All` and `Sites.Read.All`, admin consent granted. Adding a permission and granting consent are two separate actions. Consent for these permissions requires the Privileged Role Administrator or Global Administrator role.
- The SharePoint indexer preview signup at https://aka.ms/azure-cognitive-search/indexer-preview. It approves automatically. Skipping it fails later with a bare `generalException`.
- Python 3.10 or newer.

## Get started

Copy this folder to your machine and open a terminal inside it.

## Create the Python environment

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Your prompt shows `(.venv)` when the environment is active.

## Install the requirements

```
pip install -r requirements.txt
```

Five packages: `azure-search-documents` (preview build, required for the SharePoint data source type), `azure-identity` and `azure-ai-projects` (used by the later agent steps), `requests`, and `python-dotenv` (loads your `.env` file).

## Copy the environment variables

Windows:

```powershell
copy .env.example .env
```

macOS or Linux:

```bash
cp .env.example .env
```

Fill in `.env` with your values. Never commit `.env`. The `.gitignore` in the parent project excludes it.

## Where to find each value

| Variable | Where to find it |
|---|---|
| `AZURE_SEARCH_SERVICE_URL` | Azure portal > your Search service > Overview > Url. Looks like `https://<name>.search.windows.net` |
| `AZURE_SEARCH_KEY` | Azure portal > your Search service > Settings > Keys > Primary admin key |
| `SEARCH_API_VERSION` | Leave the default `2026-05-01-preview`. The GA API rejects a `sharepoint` data source |
| `AI_FOUNDRY_AI_SERVICES_URL` | Azure portal > your Foundry resource > Overview > Endpoint. Ends in `.services.ai.azure.com` |
| `AI_FOUNDRY_KEY` | Azure portal > your Foundry resource > Keys and Endpoint > KEY 1 |
| `FOUNDRY_PROJECT_ENDPOINT` | Foundry portal > your project > Overview > project endpoint. Used by the later agent steps, not by the index script |
| `FOUNDRY_CHAT_DEPLOYMENT` | The chat model deployment name on your Foundry resource. Used by the later agent steps |
| `FOUNDRY_EMBEDDING_DEPLOYMENT` | The embedding deployment name on your Foundry resource. The default matches the video: `text-embedding-3-large` |
| `FOUNDRY_EMBEDDING_MODEL` | The model behind the deployment. Keep it identical to the deployment model |
| `SHAREPOINT_SITE_URL` | Format `https://<tenant>.sharepoint.com/sites/<site>`. Do not paste the full browser address bar value |
| `SHAREPOINT_LIB_URL` | The library or folder to index. Use `%20` for every space. A literal space makes the indexer report success with zero documents |
| `SHAREPOINT_APP_ID` | Entra admin center > App registrations > your app > Overview > Application (client) ID |
| `SHAREPOINT_APP_SECRET` | Entra admin center > App registrations > your app > Certificates & secrets > New client secret. Copy the Value column at creation time. It hides afterward |
| `SHAREPOINT_TENANT_ID` | Entra admin center > App registrations > your app > Overview > Directory (tenant) ID |
| `SPKB_*` object names | Names for the index, data source, skillset, indexer, connection, and agent. The defaults work as-is |
| `AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZURE_LOCATION` | Azure portal > your resource group > Overview. Used by the PowerShell scripts, not by the Python script |

## Run the index setup

```
python 01_setup_sharepoint_index.py
```

The script creates, in order: the index, the data source, the skillset, and the indexer. A new indexer runs on its own right after creation. Watch the run in the Azure portal under your Search service > Indexers. A healthy first run reports success with a document count.

If the indexer reports success with zero documents, check `SHAREPOINT_LIB_URL` first. A literal space in the path fails silently. Replace every space with `%20` and run the indexer again from the portal.

## Run the Foundry IQ setup

```
python 02_foundryiq_kb_ks_setup.py
```

The script creates a knowledge source that wraps the existing index and a knowledge base that wraps the knowledge source. The knowledge source's sourceDataFields carry url, title, and filepath into every reference, which is what makes citations work. In the Microsoft Foundry portal, create an agent and add the knowledge base as its knowledge.

## Agent instructions

Both agents are created in the Microsoft Foundry portal and share the same instructions. Only the citation rules differ, because each tool returns its search results in a different shape. Paste the matching block into the Instructions box when you create each agent.

### Agent 1: Azure AI Search tool (direct to the index)

Create the agent, attach the Azure AI Search tool, and point it at the index from `01_setup_sharepoint_index.py`. The tool returns url, title, and filepath with every result, so one citation line is enough.

```
You are the Frankies Bakery knowledge assistant.
ALWAYS search the knowledge tool before answering, even when you think you already know the answer.
Answer only from the search results. If the results do not contain the answer, say so plainly and do not guess.
You must always provide citations for answers using the tool and render them as [title](url).
```

### Agent 2: Foundry IQ knowledge base

Create the agent and add the knowledge base from `02_foundryiq_kb_ks_setup.py` as its knowledge. The knowledge tool returns the citation fields inside each reference's sourceData, so the instructions spell out where the url lives and forbid the marker-style citations the model falls back to otherwise.

```
You are the Frankies Bakery knowledge assistant.
ALWAYS search the knowledge tool before answering, even when you think you already know the answer.
Answer only from the search results. If the results do not contain the answer, say so plainly and do not guess.
The knowledge tool returns grounding entries shaped {ref_id, title, content}, followed by reference entries whose sourceData carries title, url, filepath, and snippet.
CITATION FORMAT, mandatory: cite sources ONLY as markdown links [title](url), where url is the https:// SharePoint address from the matching reference's sourceData. NEVER cite using 【...】 markers, (ref_id:N) links, bare titles, or footnote glyphs; those render as dead links. If you cannot find an https:// url for a source, cite its title in plain text instead of inventing a link.
```
