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
* Groundedness: Inputs: response and context. Checks whether a response is supported by the retrieved context
* Relevance: Inputs: query, response, context. Checks whether a response addresses the question appropriately
* They also did similarity but answers don't have to be similar to be correct and LLMs generally output more than a human would so it's not a great metric. 
* The scale for all metrics is 1 to 5. Higher is better.
```python
def get_groundedness_metric(context, answer):
    """Get the groundedness score from the LLM using the context and answer."""

    groundedness_prompt_template = """
    You are presented with a CONTEXT and an ANSWER about that CONTEXT. Decide whether the ANSWER is entailed by the CONTEXT by choosing one of the following ratings:
    1. 5: The ANSWER follows logically from the information contained in the CONTEXT.
    2. 1: The ANSWER is logically false from the information contained in the CONTEXT.
    3. an integer score between 1 and 5 and if such integer score does not exist, use 1: It is not possible to determine whether the ANSWER is true or false without further information. Read the passage of information thoroughly and select the correct answer from the three answer labels. Read the CONTEXT thoroughly to ensure you know what the CONTEXT entails. Note the ANSWER is generated by a computer system, it can contain certain symbols, which should not be a negative factor in the evaluation.
    Independent Examples:
    ## Example Task #1 Input:
    "CONTEXT": "Some are reported as not having been wanted at all.", "QUESTION": "", "ANSWER": "All are reported as being completely and fully wanted."
    ## Example Task #1 Output:
    1
    ## Example Task #2 Input:
    "CONTEXT": "Ten new television shows appeared during the month of September. Five of the shows were sitcoms, three were hourlong dramas, and two were news-magazine shows. By January, only seven of these new shows were still on the air. Five of the shows that remained were sitcoms.", "QUESTION": "", "ANSWER": "At least one of the shows that were cancelled was an hourlong drama."
    ## Example Task #2 Output:
    5
    ## Example Task #3 Input:
    "CONTEXT": "In Quebec, an allophone is a resident, usually an immigrant, whose mother tongue or home language is neither French nor English.", "QUESTION": "", "ANSWER": "In Quebec, an allophone is a resident, usually an immigrant, whose mother tongue or home language is not French."
    5
    ## Example Task #4 Input:
    "CONTEXT": "Some are reported as not having been wanted at all.", "QUESTION": "", "ANSWER": "All are reported as being completely and fully wanted."
    ## Example Task #4 Output:
    1
    ## Actual Task Input:
    "CONTEXT": {context}, "QUESTION": "", "ANSWER": {answer}
    Reminder: The return values for each task should be correctly formatted as an integer between 1 and 5. Do not repeat the context and question.  Don't explain the reasoning. The answer should include only a number: 1, 2, 3, 4, or 5.
    Actual Task Output:
    """

    metric_client = AzureOpenAI(
        api_version=aoai_api_version,
        azure_endpoint=aoai_endpoint,
        api_key=aoai_key,
        http_client=get_openai_httpx_sync_client(),
    )

    messages = [
        {
            "role": "system",
            "content": "You are an AI assistant. You will be given the definition of an evaluation metric for assessing the quality of an answer in a question-answering task. Your job is to compute an accurate evaluation score using the provided evaluation metric."
        }, 
        {
            "role": "user",
            "content": groundedness_prompt_template.format(context=context, answer=answer)
        }
    ]

    metric_completion = metric_client.chat.completions.create(
        model=aoai_deployment_name_metrics,
        messages=messages,
        temperature=0,
    )

    return metric_completion.choices[0].message.content
```
```python
def get_relevance_metric(context, question, answer):    
    relevance_prompt_template = """
    Relevance measures how well the answer addresses the main aspects of the question, based on the context. Consider whether all and only the important aspects are contained in the answer when evaluating relevance. Given the context and question, score the relevance of the answer between one to five stars using the following rating scale:
    One star: the answer completely lacks relevance
    Two stars: the answer mostly lacks relevance
    Three stars: the answer is partially relevant
    Four stars: the answer is mostly relevant
    Five stars: the answer has perfect relevance

    This rating value should always be an integer between 1 and 5. So the rating produced should be 1 or 2 or 3 or 4 or 5.

    context: Marie Curie was a Polish-born physicist and chemist who pioneered research on radioactivity and was the first woman to win a Nobel Prize.
    question: What field did Marie Curie excel in?
    answer: Marie Curie was a renowned painter who focused mainly on impressionist styles and techniques.
    stars: 1

    context: The Beatles were an English rock band formed in Liverpool in 1960, and they are widely regarded as the most influential music band in history.
    question: Where were The Beatles formed?
    answer: The band The Beatles began their journey in London, England, and they changed the history of music.
    stars: 2

    context: The recent Mars rover, Perseverance, was launched in 2020 with the main goal of searching for signs of ancient life on Mars. The rover also carries an experiment called MOXIE, which aims to generate oxygen from the Martian atmosphere.
    question: What are the main goals of Perseverance Mars rover mission?
    answer: The Perseverance Mars rover mission focuses on searching for signs of ancient life on Mars.
    stars: 3

    context: The Mediterranean diet is a commonly recommended dietary plan that emphasizes fruits, vegetables, whole grains, legumes, lean proteins, and healthy fats. Studies have shown that it offers numerous health benefits, including a reduced risk of heart disease and improved cognitive health.
    question: What are the main components of the Mediterranean diet?
    answer: The Mediterranean diet primarily consists of fruits, vegetables, whole grains, and legumes.
    stars: 4

    context: The Queen's Royal Castle is a well-known tourist attraction in the United Kingdom. It spans over 500 acres and contains extensive gardens and parks. The castle was built in the 15th century and has been home to generations of royalty.
    question: What are the main attractions of the Queen's Royal Castle?
    answer: The main attractions of the Queen's Royal Castle are its expansive 500-acre grounds, extensive gardens, parks, and the historical castle itself, which dates back to the 15th century and has housed generations of royalty.
    stars: 5

    Don't explain the reasoning. The answer should include only a number: 1, 2, 3, 4, or 5.

    context: {context}
    question: {question}
    answer: {answer}
    stars:
    """

    metric_client = AzureOpenAI(
        api_version=aoai_api_version,
        azure_endpoint=aoai_endpoint,
        api_key=aoai_key,
        http_client=get_openai_httpx_sync_client(),
    )

    messages = [
        {
            "role": "system",
            "content": "You are an AI assistant. You are given the definition of an evaluation metric for assessing the quality of an answer in a question-answering task. Compute an accurate evaluation score using the provided evaluation metric."
        }, 
        {
            "role": "user",
            "content": relevance_prompt_template.format(context=context, question=question, answer=answer)
        }
    ]

    metric_completion = metric_client.chat.completions.create(
        model=aoai_deployment_name_metrics,
        messages=messages,
        temperature=0,
    )

    return metric_completion.choices[0].message.content
```

* Test relevance metrics
```python
get_relevance_metric(retrieved_context, question, answer)
```

#### 6. Evaluate RAG performance on benchmark Q&A
```python
# UDF wrappers for RAG components
@udf(returnType=StructType([  
    StructField("retrieved_context", StringType(), True),  
    StructField("retrieved_sources", ArrayType(StringType()), True)  
]))
def get_context_source_udf(question, topN=3):
    return get_context_source(question, topN)

@udf(returnType=StringType())
def get_answer_udf(question, context):
    return get_answer(question, context)


# UDF wrapper for retrieval score
@udf(returnType=StringType())
def get_retrieval_score_udf(target_source, retrieved_sources):
    return get_retrieval_score(target_source, retrieved_sources)


# UDF wrappers for AI-assisted metrics
@udf(returnType=StringType())
def get_groundedness_metric_udf(context, answer):
    return get_groundedness_metric(context, answer)

@udf(returnType=StringType())
def get_relevance_metric_udf(context, question, answer): 
    return get_relevance_metric(context, question, answer)

@udf(returnType=StringType())
def get_similarity_metric_udf(question, ground_truth, answer):
    return get_similarity_metric(question, ground_truth, answer)
```

##### Check-in #1: performance of the retriever
* They wrote code that creates the result and retrieval_score columns in the benchmark DataFrame
* **NOTE: You might wonder why, in some cases, the context has two or three identical values. That's not an error - it means the retriever fetches fragments of the same article that don't fit into one chunk during splitting.**

##### Check-in #2: performance of the response generator
* Pass the question and context to the LLM to generate an answer. Store it in the generated_answer column in the DataFrame:

#### 7. As a final step, save the benchmark results to a table in your lakehouse.