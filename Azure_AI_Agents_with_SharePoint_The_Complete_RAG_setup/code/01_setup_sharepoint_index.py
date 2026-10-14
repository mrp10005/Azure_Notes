"""
Demo 1, step 1: the Classic Search pipeline over SharePoint.

Creates the data source, index, skillset, and indexer that pull Frankies Bakery
documents out of SharePoint and into an Azure AI Search index whose schema is
built for citations.

The citation contract, which is the whole point of this script:

  url       <- metadata_spo_item_weburi   the clickable SharePoint link
  title     <- metadata_spo_item_name     the clean filename shown as the label
  filepath  <- metadata_spo_item_weburi   backup carrier for the same link

  All three MUST be searchable=True. The Foundry grounding layer issues a
  $select follow-up query after the initial search and only includes a field in
  that $select when the field is searchable. A field that is retrievable but not
  searchable sits in the index and never reaches the agent.

  Two more conditions that silently break citations:
    - semantic title_field must point at `title`, not at the chunk body
    - indexProjections must copy url/title/filepath onto EVERY chunk, or only
      the parent document carries them and the chunks the agent sees do not

  Never map metadata_spo_item_path. That is a Graph API relative path
  (/drives/b!.../root:/file.pdf), not a browsable URL.

Environment variables (.env): see .env.example

Authentication: the SharePoint connector needs the app secret in the data source
connection string. Everything else uses the search admin key. Run az login first.

Run: python 02_classic_index.py
"""

import os
import sys

from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.search.documents.indexes import SearchIndexClient, SearchIndexerClient
from azure.search.documents.indexes.models import (
    SearchField,
    SearchFieldDataType,
    SearchIndex,
    VectorSearch,
    HnswAlgorithmConfiguration,
    HnswParameters,
    VectorSearchProfile,
    AzureOpenAIVectorizer,
    AzureOpenAIVectorizerParameters,
    SemanticConfiguration,
    SemanticSearch,
    SemanticPrioritizedFields,
    SemanticField,
    SearchIndexerDataSourceConnection,
    SearchIndexerDataContainer,
    SplitSkill,
    AzureOpenAIEmbeddingSkill,
    InputFieldMappingEntry,
    OutputFieldMappingEntry,
    SearchIndexerSkillset,
    CognitiveServicesAccountKey,
    SearchIndexerIndexProjection,
    SearchIndexerIndexProjectionSelector,
    SearchIndexerIndexProjectionsParameters,
    IndexProjectionMode,
    SearchIndexer,
    IndexingParameters,
    IndexingParametersConfiguration,
    FieldMapping,
)

sys.stdout.reconfigure(encoding="utf-8")
load_dotenv()

SEARCH_URL = os.environ["AZURE_SEARCH_SERVICE_URL"]
SEARCH_KEY = os.environ["AZURE_SEARCH_KEY"]

FOUNDRY_URL = os.environ["AI_FOUNDRY_AI_SERVICES_URL"]
FOUNDRY_KEY = os.environ["AI_FOUNDRY_KEY"]
EMBED_DEPLOYMENT = os.getenv("FOUNDRY_EMBEDDING_DEPLOYMENT", "text-embedding-3-large")
EMBED_MODEL = os.getenv("FOUNDRY_EMBEDDING_MODEL", "text-embedding-3-large")

SP_SITE = os.environ["SHAREPOINT_SITE_URL"]
SP_LIB = os.environ["SHAREPOINT_LIB_URL"]
SP_APP_ID = os.environ["SHAREPOINT_APP_ID"]
SP_APP_SECRET = os.environ["SHAREPOINT_APP_SECRET"]
SP_TENANT_ID = os.environ["SHAREPOINT_TENANT_ID"]

INDEX_NAME = os.getenv("SPKB_INDEX_NAME", "spkb-sharepoint-demo-index")
DATASOURCE_NAME = os.getenv("SPKB_DATASOURCE_NAME", "spkb-sharepoint-demo-datasource")
SKILLSET_NAME = os.getenv("SPKB_SKILLSET_NAME", "spkb-sharepoint-demo-skillset")
INDEXER_NAME = os.getenv("SPKB_INDEXER_NAME", "spkb-sharepoint-demo-indexer")

# text-embedding-3-large emits 3072 dimensions natively.
EMBED_DIMENSIONS = 3072

# The SharePoint data source type only exists on the preview API. On the GA API
# you get: Data source type 'sharepoint' is not supported.
# 05_01 is the version the current docs describe; 11_01 is the older one that the
# earlier Frankies Bakery work ran on. 00_check_prereqs.py settles which is live.
API_VERSION = os.getenv("SEARCH_API_VERSION", "2026-05-01-preview")

credential = AzureKeyCredential(SEARCH_KEY)
index_client = SearchIndexClient(endpoint=SEARCH_URL, credential=credential, api_version=API_VERSION)
indexer_client = SearchIndexerClient(endpoint=SEARCH_URL, credential=credential, api_version=API_VERSION)


def create_index():
    print(f"Creating index: {INDEX_NAME}")

    fields = [
        SearchField(
            name="uid",
            type=SearchFieldDataType.String,
            key=True,
            searchable=True,
            sortable=True,
            analyzer_name="keyword",
        ),
        SearchField(
            name="snippet_parent_id",
            type=SearchFieldDataType.String,
            searchable=False,
            filterable=True,
            retrievable=True,
        ),
        SearchField(
            name="snippet",
            type=SearchFieldDataType.String,
            searchable=True,
            retrievable=True,
        ),
        SearchField(
            name="snippet_vector",
            type=SearchFieldDataType.Collection(SearchFieldDataType.Single),
            searchable=True,
            retrievable=False,
            vector_search_dimensions=EMBED_DIMENSIONS,
            vector_search_profile_name="spkb-vector-profile",
        ),
        # ── The three citation fields. searchable=True on all of them. ──────────
        SearchField(name="url", type=SearchFieldDataType.String, searchable=True, retrievable=True),
        SearchField(name="title", type=SearchFieldDataType.String, searchable=True, retrievable=True),
        SearchField(name="filepath", type=SearchFieldDataType.String, searchable=True, retrievable=True),
    ]

    vector_search = VectorSearch(
        profiles=[
            VectorSearchProfile(
                name="spkb-vector-profile",
                algorithm_configuration_name="spkb-hnsw",
                vectorizer_name="spkb-vectorizer",
            )
        ],
        algorithms=[
            HnswAlgorithmConfiguration(
                name="spkb-hnsw",
                parameters=HnswParameters(metric="cosine", m=4, ef_construction=400, ef_search=500),
            )
        ],
        vectorizers=[
            AzureOpenAIVectorizer(
                vectorizer_name="spkb-vectorizer",
                kind="azureOpenAI",
                parameters=AzureOpenAIVectorizerParameters(
                    resource_url=FOUNDRY_URL,
                    deployment_name=EMBED_DEPLOYMENT,
                    model_name=EMBED_MODEL,
                    api_key=FOUNDRY_KEY,
                ),
            )
        ],
    )

    # title_field must be `title`. Point it at `snippet` and the semantic ranker
    # treats chunk body text as the document title, which produces garbage captions.
    semantic_config = SemanticConfiguration(
        name="spkb-semantic-config",
        prioritized_fields=SemanticPrioritizedFields(
            title_field=SemanticField(field_name="title"),
            content_fields=[SemanticField(field_name="snippet")],
        ),
    )

    index = SearchIndex(
        name=INDEX_NAME,
        fields=fields,
        vector_search=vector_search,
        semantic_search=SemanticSearch(
            default_configuration_name="spkb-semantic-config",
            configurations=[semantic_config],
        ),
    )

    result = index_client.create_or_update_index(index)
    print(f"  Index created: {result.name}")


def create_datasource():
    print(f"Creating datasource: {DATASOURCE_NAME}")

    connection_string = (
        f"SharePointOnlineEndpoint={SP_SITE};"
        f"ApplicationId={SP_APP_ID};"
        f"ApplicationSecret={SP_APP_SECRET};"
        f"TenantId={SP_TENANT_ID}"
    )

    # container.name is literally the string "useQuery" when you scope with a query.
    # Use includeFolder= for a folder inside a library, includeLibrary= for a library root.
    container = SearchIndexerDataContainer(name="useQuery", query=f"includeFolder={SP_LIB}")

    data_source = SearchIndexerDataSourceConnection(
        name=DATASOURCE_NAME,
        type="sharepoint",
        connection_string=connection_string,
        container=container,
    )

    result = indexer_client.create_or_update_data_source_connection(data_source)
    print(f"  Datasource created: {result.name}")


def create_skillset():
    print(f"Creating skillset: {SKILLSET_NAME}")

    split_skill = SplitSkill(
        name="SplitSkill",
        context="/document",
        text_split_mode="pages",
        default_language_code="en",
        maximum_page_length=2000,
        page_overlap_length=200,
        maximum_pages_to_take=0,
        inputs=[InputFieldMappingEntry(name="text", source="/document/content")],
        outputs=[OutputFieldMappingEntry(name="textItems", target_name="pages")],
    )

    # api_key is required. Without it the skill authenticates as the SEARCH
    # SERVICE managed identity, which has no role on the Foundry account, and the
    # indexer fails with PermissionDenied.
    embedding_skill = AzureOpenAIEmbeddingSkill(
        name="AzureOpenAIEmbeddingSkill",
        context="/document/pages/*",
        resource_url=FOUNDRY_URL,
        deployment_name=EMBED_DEPLOYMENT,
        model_name=EMBED_MODEL,
        dimensions=EMBED_DIMENSIONS,
        api_key=FOUNDRY_KEY,
        inputs=[InputFieldMappingEntry(name="text", source="/document/pages/*")],
        outputs=[OutputFieldMappingEntry(name="embedding", target_name="text_vector")],
    )

    # This is the step people miss. url/title/filepath arrive on /document/* from
    # the indexer field mappings. Projecting them here copies the values onto every
    # chunk, so each search result the agent sees carries its own citation.
    index_projections = SearchIndexerIndexProjection(
        selectors=[
            SearchIndexerIndexProjectionSelector(
                target_index_name=INDEX_NAME,
                parent_key_field_name="snippet_parent_id",
                source_context="/document/pages/*",
                mappings=[
                    InputFieldMappingEntry(name="snippet_vector", source="/document/pages/*/text_vector"),
                    InputFieldMappingEntry(name="snippet", source="/document/pages/*"),
                    InputFieldMappingEntry(name="url", source="/document/url"),
                    InputFieldMappingEntry(name="title", source="/document/title"),
                    InputFieldMappingEntry(name="filepath", source="/document/filepath"),
                ],
            )
        ],
        parameters=SearchIndexerIndexProjectionsParameters(
            projection_mode=IndexProjectionMode.SKIP_INDEXING_PARENT_DOCUMENTS
        ),
    )

    skillset = SearchIndexerSkillset(
        name=SKILLSET_NAME,
        skills=[split_skill, embedding_skill],
        cognitive_services_account=CognitiveServicesAccountKey(key=FOUNDRY_KEY),
        index_projection=index_projections,
    )

    result = indexer_client.create_or_update_skillset(skillset)
    print(f"  Skillset created: {result.name}")


def create_indexer():
    print(f"Creating indexer: {INDEXER_NAME}")

    parameters = IndexingParameters(
        configuration=IndexingParametersConfiguration(data_to_extract="contentAndMetadata")
    )

    field_mappings = [
        FieldMapping(source_field_name="metadata_spo_item_weburi", target_field_name="url"),
        FieldMapping(source_field_name="metadata_spo_item_weburi", target_field_name="filepath"),
        FieldMapping(source_field_name="metadata_spo_item_name", target_field_name="title"),
    ]

    indexer = SearchIndexer(
        name=INDEXER_NAME,
        data_source_name=DATASOURCE_NAME,
        skillset_name=SKILLSET_NAME,
        target_index_name=INDEX_NAME,
        field_mappings=field_mappings,
        parameters=parameters,
    )

    result = indexer_client.create_or_update_indexer(indexer)
    print(f"  Indexer created: {result.name}")
    print("  A new indexer runs on its own after creation. Watch it in the portal:")
    print("  Search service > Indexers > " + INDEXER_NAME)


if __name__ == "__main__":
    print("=== Demo 1: Classic Search over SharePoint ===")
    print(f"API version: {API_VERSION}\n")
    create_index()
    create_datasource()
    create_skillset()
    create_indexer()
    print("\nDone.")

