# Evaluate RAG performance in Fabric
* https://learn.microsoft.com/en-us/fabric/data-science/tutorial-evaluate-rag-performance
* Measures two things
    1. whether the retriever finds the correct source document in Azure AI Search
    2. whether the generated answer stays grounded in the retrieved context
* By the end of the tutorial, you have a repeatable benchmark workflow to compare prompt and retrieval settings, track regressions, and evaluate response quality before production use.
* Focuses
    1. Set up Azure OpenAI and Azure AI Search services
    2. Define deterministic and AI-assisted metrics
    3. Create a q and a dataset
    4. Check-in 1: evaluate retriever performance using top-N accuracy
    5. Check-in 2: evaluate response generation using groundedness, relevance, and similarity metrics
    6. Save and compare evaluation results in OneLake
* **NOTE: They using**
    **1. MSFT Fabric workspace and lakehouse**
    **2. Azure AI Foundry w/ an Azure OpenAI resource and deployed chat an embedding models**
    **3. An Azure AI Search service with a vector index that contains the embedded content created in the earlier tutorial**

#### 1. Set up access to Azure OpenAI and Azure AI Search
* Define endpoints and required keys
```python
# Enter your Azure OpenAI service values.
# Use the deployment names you created in Azure OpenAI, not the base model name.
aoai_endpoint = "https://<your-resource-name>.openai.azure.com"  
aoai_key = "<your-azure-openai-key>"  
aoai_deployment_name_embeddings = "<your-embedding-deployment-name>"
aoai_deployment_name_query = "<your-chat-deployment-name>"
aoai_deployment_name_metrics = "<your-chat-deployment-name>"
aoai_api_version = "2025-04-01-preview"

# Set up Azure AI Search.
aisearch_index_name = "<your-index-name>"  
aisearch_api_key = "<your-search-key>"  
aisearch_endpoint = "https://<your-resource-name>.search.windows.net"
```

* define a function wrapper with a prompt to query the RAG system
```python
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

import os, requests, json

from datetime import datetime, timedelta
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient

from pyspark.sql import functions as F
from pyspark.sql.functions import to_timestamp, current_timestamp, concat, col, split, explode, udf, monotonically_increasing_id, when, rand, coalesce, lit, input_file_name, regexp_extract, concat_ws, length, ceil
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, TimestampType, ArrayType, FloatType
from pyspark.sql import Row
import pandas as pd
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.models import (
    VectorizedQuery,
)
from azure.search.documents.indexes.models import (  
    SearchIndex,  
    SearchField,  
    SearchFieldDataType,  
    SimpleField,  
    SearchableField,   
    SemanticConfiguration,  
    SemanticPrioritizedFields,
    SemanticField,  
    SemanticSearch,
    VectorSearch,  
    HnswAlgorithmConfiguration,
    HnswParameters,  
    VectorSearchProfile,
    VectorSearchAlgorithmKind,
    VectorSearchAlgorithmMetric,
)

import openai
from openai import AzureOpenAI
from synapse.ml.fabric.credentials import get_openai_httpx_sync_client
import uuid
import matplotlib.pyplot as plt
from synapse.ml.featurize.text import PageSplitter
import ipywidgets as widgets
from IPython.display import display as w_display

# Configure access to the Azure OpenAI endpoint.
# In Fabric, use the built-in HTTP client helper so authentication is handled correctly.
embed_client = AzureOpenAI(
    api_version=aoai_api_version,
    azure_endpoint=aoai_endpoint,
    api_key=aoai_key,
    http_client=get_openai_httpx_sync_client(),
)

chat_client = AzureOpenAI(
    azure_endpoint=aoai_endpoint,
    api_key=aoai_key,
    api_version=aoai_api_version,
    http_client=get_openai_httpx_sync_client(),
)

# Configure access to Azure AI Search.
search_client = SearchClient(
    aisearch_endpoint,
    aisearch_index_name,
    credential=AzureKeyCredential(aisearch_api_key)
)
```

#### 2. RAG Components
* retriever (get_context_source)
* response generator (get_answer)
* topN parameter lets you set how many relevant resources to retrieve (this tutorial uses 3, but the optimal value can vary by dataset
```python
# Implement retriever
def get_context_source(question, topN=3):
    """
    Retrieves contextual information and sources related to a given question using embeddings and a vector search.  
    Parameters:  
    question (str): The question for which the context and sources are to be retrieved.  
    topN (int, optional): The number of top results to retrieve. Default is 3.  
      
    Returns:  
    List: A list containing two elements:  
        1. A string with the concatenated retrieved context.  
        2. A list of retrieved source paths.  
    """
    query_embedding = embed_client.embeddings.create(
        input=question,
        model=aoai_deployment_name_embeddings,
    ).data[0].embedding

    vector_query = VectorizedQuery(vector=query_embedding, k_nearest_neighbors=topN, fields="Embedding")

    results = search_client.search(   
        vector_queries=[vector_query],
        top=topN,
    )

    retrieved_context = ""
    retrieved_sources = []
    for result in results:
        retrieved_context += result['ExtractedPath'] + "\n" + result['Chunk'] + "\n\n"
        retrieved_sources.append(result['ExtractedPath'])

    return [retrieved_context, retrieved_sources]

# Implement response generator
def get_answer(question, context):
    """  
    Generates a response to a given question using provided context and an Azure OpenAI model.  
    
    Parameters:  
        question (str): The question that needs to be answered.  
        context (str): The contextual information related to the question that will help generate a relevant response.  
    
    Returns:  
        str: The response generated by the Azure OpenAI model based on the provided question and context.  
    """
    messages = [
        {
            "role": "system",
            "content": "You are a chat assistant. Use provided text to ground your response. Give a one-word answer when possible ('yes'/'no' is OK where appropriate, no details). Unnecessary words incur a $500 penalty."
        }
    ]

    messages.append(
        {
            "role": "user", 
            "content": question + "\n" + context,
        },
    )

    chat_completion = chat_client.chat.completions.create(
        model=aoai_deployment_name_query,
        messages=messages,
    )

    return chat_completion.choices[0].message.content
```

#### 3. Dataset and save this as a dataframe to create a benchmark
* **Key fields: Question, Answer, ExtractedPath**
* ArticleTitle: Name of the Wikipedia article the questions and answers come from
* Question: Manually written question about the article
* Answer: Manually written answer based on the article
* DifficultyFromQuestioner: Difficulty rating the question author assigns (easy, medium, hard)
* DifficultyFromAnswerer: Difficulty rating the evaluator assigns; can differ from DifficultyFromQuestioner (easy, medium, hard)
* ExtractedPath: Path to the original article (an article can have multiple question-answer pairs)
* text: Cleaned Wikipedia article text

#### 4. Establish metrics
* Define a deterministic metric to evaluate the retriever. 
* It checks whether the retrieved sources list includes the ground truth source. This metric is a top-N accuracy score because the topN parameter sets the number of retrieved sources.
```python
def get_retrieval_score(target_source, retrieved_sources):
    if target_source in retrieved_sources: 
        return 1
    else: 
        return 0
print("Retrieved sources:", retrieved_sources)
get_retrieval_score("S08/data/set1/a9", retrieved_sources)
```

#### 5. AI-Assisted Metrics: LLM-as-judge approach for evaluating answer quality