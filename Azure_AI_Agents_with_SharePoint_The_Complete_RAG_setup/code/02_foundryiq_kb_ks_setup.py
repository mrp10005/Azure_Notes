"""
Demo 2: Foundry IQ over the index you already built.

Creates the two objects Foundry IQ needs on your Azure AI Search service:

  knowledge source  ->  wraps the existing SharePoint index
  knowledge base    ->  wraps the knowledge source; this is what an agent
                        in the Microsoft Foundry portal connects to

Run 01_setup_sharepoint_index.py first so the index exists and has documents.

The sourceDataFields list on the knowledge source tells retrieval which index
fields to return with every reference. Include url, title, and filepath so the
agent receives what it needs to cite the SharePoint documents.

Environment variables (.env): see .env.example

Run: python 02_foundryiq_kb_ks_setup.py
"""

import os
import sys

from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    KnowledgeBase,
    KnowledgeSourceReference,
    SearchIndexFieldReference,
    SearchIndexKnowledgeSource,
    SearchIndexKnowledgeSourceParameters,
)
from azure.search.documents.knowledgebases.models import (
    KnowledgeRetrievalMinimalReasoningEffort,
)

sys.stdout.reconfigure(encoding="utf-8")
load_dotenv()

SEARCH_URL = os.environ["AZURE_SEARCH_SERVICE_URL"]
SEARCH_KEY = os.environ["AZURE_SEARCH_KEY"]
API_VERSION = os.getenv("SEARCH_API_VERSION", "2026-05-01-preview")

INDEX_NAME = os.getenv("SPKB_INDEX_NAME", "spkb-sharepoint-index")
KS_NAME = os.getenv("SPKB_KNOWLEDGE_SOURCE_NAME", "spkb-sharepoint-knowledgesource-demo")
KB_NAME = os.getenv("SPKB_KNOWLEDGE_BASE_NAME", "spkb-sharepoint-knowledgebase-demo")

client = SearchIndexClient(
    endpoint=SEARCH_URL, credential=AzureKeyCredential(SEARCH_KEY), api_version=API_VERSION
)


def create_knowledge_source():
    print(f"Creating knowledge source: {KS_NAME}")
    knowledge_source = SearchIndexKnowledgeSource(
        name=KS_NAME,
        description="Frankies Bakery SharePoint documents, served from the existing index",
        search_index_parameters=SearchIndexKnowledgeSourceParameters(
            search_index_name=INDEX_NAME,
            semantic_configuration_name="spkb-semantic-config",
            source_data_fields=[
                SearchIndexFieldReference(name="title"),
                SearchIndexFieldReference(name="url"),
                SearchIndexFieldReference(name="filepath"),
                SearchIndexFieldReference(name="snippet"),
            ],
        ),
    )
    result = client.create_or_update_knowledge_source(knowledge_source=knowledge_source)
    print(f"  created: {result.name}")


def create_knowledge_base():
    print(f"Creating knowledge base: {KB_NAME}")
    knowledge_base = KnowledgeBase(
        name=KB_NAME,
        description="Frankies Bakery knowledge base over the SharePoint knowledge source",
        knowledge_sources=[KnowledgeSourceReference(name=KS_NAME)],
        output_mode="extractiveData",
        retrieval_reasoning_effort=KnowledgeRetrievalMinimalReasoningEffort(),
        models=[],
    )
    result = client.create_or_update_knowledge_base(knowledge_base=knowledge_base)
    print(f"  created: {result.name}")


def main():
    create_knowledge_source()
    create_knowledge_base()
    print("\nDone. In the Microsoft Foundry portal, create an agent and add")
    print(f"the knowledge base '{KB_NAME}' as its knowledge.")


if __name__ == "__main__":
    main()
