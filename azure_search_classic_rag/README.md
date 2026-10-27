# Very basic example for high level understanding
* https://github.com/Azure-Samples/azure-search-classic-rag/tree/main
* classic pattern for building RAG solutions on Azure AI Search. Classic RAG uses the original search engine pipeline instead of agentic retrieval, with no LLM integration except for at the end of the pipeline when you pass the search results to an LLM for answer formulation

## Steps:
1. Create the index
    1. Create an index
        * Include fields like: parent_id, title, Person/Location/Organization, chunk_id, chunk, text_vector
    2. Configure the vector search configuration 
        * Includes:
            * VectorSearch: HNSW
            * Embedding model
    3. Semantic config and semantic search
2. Create a data source connection to PDFs in Azure Blob Storage.
3. Crete the skillset
    1. chunks: Text Split skill to chunk your content
    2. embeds data: embedding skill that create vector representations of your chunked content
    3. uses entity recognition to detect location entities.
        * categories: Array of categories that should be extracted. Possible category types: "Person", "Location", "Organization"
    4. Index projection
        * Note: For the code below:
            * https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections?tabs=rest-create-index%2Crest-create-index-projection
                * If you're chunking content for either a RAG pattern or vectorization, you can specify an index projection to control one-to-many indexing, where source content (one) is projected to one or more indexes (many).
                * We recommend repeating parent fields in a single index because having different document shapes or splitting content into two indexes can be difficult to query, especially in classic search where index joins aren't supported.
4. Create a new indexer and load the index
    * Indexers are the component that sets all of the processes in motion. It drives the pipeline.
    * **In this step, create and run the indexer to retrieve the data from Blob storage, execute the skills, including chunking and vectorization, and load the index.**
5. Create the grounded_prompt
6. Add semantic ranker
    * A semantic configuration has a name and a prioritized list of fields to help optimize the inputs to semantic ranker.
    * Code below explained by gemini
        * The semantic ranker uses advanced deep learning models to understand the intent and context of a user's query, going far beyond traditional keyword matching. For this to work effectively, the search engine needs to know which fields in your index serve what purpose. This code tells Azure AI Search how to map your index fields to those specific roles.
7. Choose hybrid, vector or text search
* Note: They're doing hybrid: a keyword search on "query", with text-to-vector conversion for "vector_query". The vector query finds 50 nearest neighbor matches in the search index
```python
query="What's the NASA earth book about?"
vector_query = VectorizableTextQuery(text=query, k_nearest_neighbors=50, fields="text_vector")
```

### What this shows us
* Set up your development environment. Choose your models for embeddings and chat. Learn how to structure an index for conversational search.
* Set up an indexing pipeline that loads, chunks, embeds, and ingests searchable content.
* Retrieve searchable content using queries and a chat model.
* Maximize relevance by adding semantic ranker and a scoring profile.
* Minimize vector storage and costs.
### What is omitted
* No management of chat history and context. Chat history is typically stored and managed separately from your grounding data, which means extra steps and code. This exercise assumes atomic question and answers from the LLM and the default LLM experience.
* No per-user user security over results (what we refer to as "security trimming"). For more information and resources, start with Document-level access overview and make sure to review the links at the end of the article.

## NOTE: Notebook 4 is doing what 2 and 3 are doing but with semantic ranking and scoring profiles. My notes for 2 and 3 are good but 4 adds the semantic ranking and scoring profiles so I ONLY talk about those two for that section

## 1-introduction-and-setup.ipynb
### 1. Set up Azure resources using the Azure portal
#### Configure Azure Storage
1. Sign in to the [Azure portal](https://portal.azure.com).
2. On the Azure Storage left menu, select **Storage browser** > **Blob containers**, and then **Add container**.
3. Name the container *nasa-ebooks-pdfs-all*.
4. Upload the PDFs to the container.
5. On the left menu, select **Settings** > **Identity** and turn on system assigned managed identity.

#### Configure Azure AI Search
1. On the Azure AI Search left menu, select **Settings** > **Semantic ranker** and enable the free plan that authorizes 1,000 requests at no charge.

#### Configure Azure OpenAI
* Deploy the following models on Azure OpenAI:
- text-embedding-3-large on Azure OpenAI for embeddings
- gpt-4o on Azure OpenAI for chat completion
* Make a note of the model names and endpoint. Embedding skills and vectorizers assemble the full endpoint internally, so you only need the resource URI. For example, given `https://MY-FAKE-ACCOUNT.openai.azure.com/openai/deployments/text-embedding-3-large/embeddings?api-version=2024-06-01`, the endpoint you should provide in skill and vectorizer definitions is `https://MY-FAKE-ACCOUNT.openai.azure.com`.

#### Configure search engine role-based access to Azure Storage
* Add a role for **Storage Blob Data Reader**, assigned to the search service system-managed identity.

#### Configure search engine role-based access to Azure models
* Assign yourself *and* the search service identity permissions on Azure OpenAI. The code for this series runs locally. Requests to Azure OpenAI originate from your system. Also, embedding requests and query responses from the search engine are passed to Azure OpenAI. For these reasons, both you and the search service need permissions on Azure OpenAI.

### 2. Create a virtual environment in Visual Studio Code

### 3. Set endpoints
``` python
# Set endpoints and API keys for Azure services
AZURE_SEARCH_SERVICE: str = "PUT YOUR SEARCH SERVICE URL HERE"
# AZURE_SEARCH_KEY: str = "DELETE IF USING ROLES, OTHERWISE PUT YOUR SEARCH SERVICE ADMIN KEY HERE"
AZURE_OPENAI_ACCOUNT: str = "PUT YOUR AZURE OPENAI ACCOUNT URL HERE"
# AZURE_OPENAI_KEY: str = "DELETE IF USING ROLES, OTHERWISE PUT YOUR AZURE OPENAI KEY HERE"
AZURE_AI_MULTISERVICE_ACCOUNT: str = "PUT YOUR AZURE AI MULTISERVICE ACCOUNT URL HERE"
AZURE_AI_MULTISERVICE_KEY: str = "PUT YOUR AZURE AI MULTISERVICE KEY HERE. ROLES ARE USED TO CONNECT. KEY IS USED FOR BILLING."
AZURE_STORAGE_CONNECTION: str = "PUT YOUR AZURE STORAGE CONNECTION STRING HERE (see example below for syntax)"

# Example connection string for a search service managed identity connection:
# "ResourceId=/subscriptions/FAKE-SUBCRIPTION=ID/resourceGroups/FAKE-RESOURCE-GROUP/providers/Microsoft.Storage/storageAccounts/FAKE-ACCOUNT;"
```

### 4. Choose Models
* A RAG solution built on Azure AI Search takes a dependency on embedding models for vectorization, and on chat completion models for conversational search over your data.
#### Review models supporting built-in vectorization
* **NOTE: Embedding and chunking are handled in step 2**
* Vectorized content improves the query results in a RAG solution. Azure AI Search supports a built-in vectorization action in an indexing pipeline. It also supports vectorization at query time, converting text or image inputs into embeddings for a vector search
* Vector queries that include a text-to-vector conversion step must use the same embedding model that was used during indexing
* To meet the same-model requirement, choose embedding models that can be referenced through *skills* during indexing and through *vectorizers* during query execution.

| Client | Embedding models | Skill | Vectorizer |
|--------|------------------|-------|------------|
| Azure OpenAI | text-embedding-ada-002<br>text-embedding-3-large<br>text-embedding-3-small | [AzureOpenAIEmbedding](https://learn.microsoft.com/azure/search/cognitive-search-skill-azure-openai-embedding) | [AzureOpenAIEmbedding](https://learn.microsoft.com/azure/search/vector-search-vectorizer-azure-open-ai) |

* Deployed models in the model catalog are accessed over an AML endpoint. We use the existing AML skill for this connection.

#### Review models used for generative AI at query time
* GPT-4 and GPT-5 models are optimized to work with inputs formatted as a conversation.

### 5. Design an Index
* An index contains searchable text and vector content, plus configurations
* In a classic RAG pattern that uses a chat model for responses, you want an index designed around chunks of content that can be passed to an LLM at query time.
#### Organized around Chunks
* Whether the chunks come from one document or a thousand, the LLM ingests the information or grounding data, and formulates the response using instructions provided in a system prompt.
* You can think of your index as a large collection of chunks
#### Enhanced with generated data
* By adding skills, it's possible to recognize entities in the text and capture them in an index for use in queries and filters. 
* We include an entity recognition skill that recognizes and extracts location entities, loading it into a searchable and filterable locations field. Adding structured content to your index gives you more options for filtering, improved relevance, and more focused answers.
#### Parent-child fields in one or two indexes?
* Chunked content typically derives from a larger document. And although the schema is organized around chunks, you also want to capture properties and content at the parent level. Examples of these properties might include the parent file path, title, authors, publication date, or a summary.

#### Checklist of schema considerations
* In Azure AI Search, an index that works best for RAG workloads has these qualities:
1. Chunks can be a little dirty
2. Maintains a parent-child relationship between chunks of a document and the properties of the parent document, such as the file name, file type, title, author, and so forth
3. You should have fields for vector and hybrid content, and those fields should be attributed to support specific query behaviors, such as searchable or filterable
4. Your schema should either be flat (no complex types or structures), or you should format the complex type output as JSON before sending it to the LLM.

#### A minimal index designed for RAG workloads
* A minimal index for LLM is designed to store chunks of content. It typically includes vector fields if you want similarity search for highly relevant results. It also includes nonvector fields for human-readable inputs to the LLM for conversational search. Nonvector chunked content in the search results becomes the grounding data sent to the LLM.
* Fields must include key field ("id" in this example) and should include vector chunks for similarity search, and nonvector chunks for inputs to the LLM.

#### The index schema for this series
* chunk_id: uniquely identifies each chunk
* text_vector field: an embedding of the chunk
* chunk field: nonvector. A readable string
* title: maps to a unique metadata storage path for the blobs
* parent_id: Only parent-level field
* locations field: Stores generated content that created by the indexing pipeline

**NOTE: this example uses an integrated vectorization workload**
* dimensions property on your vector fields should be identical to the number of dimensions generated by the embedding skill used to vectorize your data.
* In this series, we use the Azure OpenAI embedding skill, which calls the text-embedding-3-large model on Azure OpenAI. The skill is specified in the next exercise. We set dimensions to 1024 in both the vector field and in the skill definition.

## 2-build-the-pipeline.ipynb
* Automated indexing pipeline for a RAG solution on Azure AI Search
* **Indexing automation is through an indexer that drives indexing and skillset execution, providing integrated data chunking and vectorization on a one-time or recurring basis for incremental updates.**

#### Create an Index
* They create a search index
    * this has fields
* They configure the vector search configuration
    * This has the actual vector search (HNSW)
    * Vectorizer - Looks like it's calling the embedding models
* Create the serach index (it's really the index)
index = SearchIndex(name=index_name, fields=fields, vector_search=vector_search)

#### Create a data source connection to PDFs in Azure Blob Storage.
* Note: There is a document limit for indexers of 16 MB per API call
* NOTE: There is AI enrichment data limits
    *  The maximum input is 50,000 characters, as measured by String.Length, for the Entity Recognition skill, Entity Linking skill, Key Phrase Extraction skill, Language Detection skill, and PII Detection skill. The Sentiment skill has a 5,000-character maximum.

#### Create a skillset
* This skillset:
    1. chunks: Text Split skill to chunk your content
    2. embeds data: embedding skill that create vector representations of your chunked content
    3. uses entity recognition to detect location entities.
        * categories: Array of categories that should be extracted. Possible category types: "Person", "Location", "Organization"
    4. Index projection
        * Note: For the code below:
            * https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections?tabs=rest-create-index%2Crest-create-index-projection
                * If you're chunking content for either a RAG pattern or vectorization, you can specify an index projection to control one-to-many indexing, where source content (one) is projected to one or more indexes (many).
                * We recommend repeating parent fields in a single index because having different document shapes or splitting content into two indexes can be difficult to query, especially in classic search where index joins aren't supported.

```python
index_projections = SearchIndexerIndexProjection(  
    selectors=[  
        SearchIndexerIndexProjectionSelector(  
            target_index_name=index_name,  
            parent_key_field_name="parent_id",  
            source_context="/document/pages/*",  
            mappings=[  
                InputFieldMappingEntry(name="chunk", source="/document/pages/*"),  
                InputFieldMappingEntry(name="text_vector", source="/document/pages/*/text_vector"),
                InputFieldMappingEntry(name="locations", source="/document/pages/*/locations"),  
                InputFieldMappingEntry(name="title", source="/document/metadata_storage_name"),  
            ],  
        ),  
    ],  
    parameters=SearchIndexerIndexProjectionsParameters(  
        projection_mode=IndexProjectionMode.SKIP_INDEXING_PARENT_DOCUMENTS  
    ),  
) 
```

#### Create an Indexer
* Indexers are the component that sets all of the processes in motion. It drives the pipeline.
* **In this step, create and run the indexer to retrieve the data from Blob storage, execute the skills, including chunking and vectorization, and load the index.**

#### Check results
* Send a query to confirm your index is operational. This request converts the text string "what's NASA's website?" into a vector for a vector search. **There is no chat or generative AI at this point. The results are verbatim content from your search index.**

## 3-search-and-generate-answers.ipynb
* Let's see how to connect Azure AI Search to an LLM for conversational search.
* The defining characteristic of a classic RAG solution on Azure AI Search is sending queries to a Large Language Model (LLM) for a conversational search experience over your indexed content.
* In this notebook: 
- Write instructions for the LLM
- Provide a query designed for LLM inputs
- Review results and explore next steps

#### Example script for prompt and query
* Shows the Python script that instantiates the clients, defines the prompt, and sets up the query.
* In this code we're using SearchClient() to actually search the index.
    * You can play around with the paramter "top". This returns the top number of chunks for the model
* Create a grounded_prompt
* Then provide the actual user query (user prompt)
* Note: They're doing hybrid: a keyword search on "query", with text-to-vector conversion for "vector_query". The vector query finds 50 nearest neighbor matches in the search index
```python
query="What's the NASA earth book about?"
vector_query = VectorizableTextQuery(text=query, k_nearest_neighbors=50, fields="text_vector")
```
* Then they set up the serach results and the chat thread
* Then call chat.completions.create()
    * **sources:** Instructions in the prompt tell the LLM to use only the information in the sources, or formatted search results

```python
sources_formatted = "=================\n".join([f'TITLE: {document["title"]}, CONTENT: {document["chunk"]}, LOCATIONS: {document["locations"]}' for document in search_results])

response = openai_client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": GROUNDED_PROMPT.format(query=query, sources=sources_formatted)
        }
    ],
    model=deployment_name
)

print(response.choices[0].message.content)
```

* **NOTE: A few times, repeating the same request caused a deterioration in the response, most likely due to confusion in the chat history, possibly with the model registering the repeated requests as dissatisfaction with the generated answer. Managing chat history is out of scope for this example, but including it in your application code should mitigate or even eliminate this behavior.**

#### Add a Filter
* Recall that you created a locations field using applied AI, populated with places recognized by the Entity Recognition skill. The field definition for locations includes the filterable attribute. 
* **NOTE: not sure how this would work for me because they put a filter into the code to only include articles with "ice"**

#### Change the Inputs
* **NOTE: Increasing or decreasing the number of inputs to the LLM can have a large effect on the response. Try running the same query again after setting top=8. When you increase the inputs, the model returns different results each time, even if the query doesn't change. Because the model is bound to the grounding data, the answer becomes more expansive as you increase size of the input. You can use relevance tuning to potentially generate more focused answers.**

#### Change the Prompt
* You can actually make it output the sources. "Sources:\n{sources}"

## 4-maximize-relevance.ipynb
### **NOTE: The code here is doing what books 2 and 3 are doing**
* **Used for improving the relevance of search results in classic RAG solutions.**
* In this example, you modify the existing search index and queries to use:
- L2 semantic ranking
- Scoring profile for document boosting
* **NOTE: This example updates the search index created by the indexing pipeline. Updates don't affect the existing content, so no rebuild is necessary and you don't need to rerun the indexer.**

### Update the index for semantic ranking and scoring profiles
* Semantic ranking and scoring profile configurations exist in the index schema
* **I'm not going to talk about the scoring profile definition because I'm not sure how that'd help me**
* https://learn.microsoft.com/en-us/azure/search/hybrid-search-how-to-query?tabs=portal#example-semantic-hybrid-search
* Whenever you use semantic ranking with vectors, make sure k is set to 50. Semantic ranker uses up to 50 matches as input. Specifying less than 50 deprives the semantic ranking models of necessary inputs.
* https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview
    * Why use hybrid search
        * Hybrid search combines the strengths of vector search and keyword search.
        * Benchmark testing on real-world and benchmark datasets indicates that hybrid retrieval with semantic ranker offers significant benefits in search relevance.
    * How does it work
        * In a search index, vector fields containing embeddings coexist with textual and numerical fields. You can formulate hybrid queries that execute simultaneously. Hybrid queries take advantage of existing text-based functionality like filtering, faceting, sorting, scoring profiles, and semantic ranking on your text fields, while executing a similarity search against vectors in a single search request.
        * Hybrid search combines results from both full-text and vector queries, which use different ranking functions such as BM25 for text, and Hierarchical Navigable Small World (HNSW) and exhaustive K Nearest Neighbors (eKNN) for vectors. An RRF algorithm merges the results. The query response provides just one result set, using RRF to rank the unified results
* A semantic configuration has a name and a prioritized list of fields to help optimize the inputs to semantic ranker.
* Code below explained by gemini
    * The semantic ranker uses advanced deep learning models to understand the intent and context of a user's query, going far beyond traditional keyword matching. For this to work effectively, the search engine needs to know which fields in your index serve what purpose. This code tells Azure AI Search how to map your index fields to those specific roles.
    * title_field (title): Identifies which field holds the title of your document or chunk. Titles carry heavy semantic weight because they usually summarize what the document is about. The semantic ranker heavily weighs this field when scoring relevance.
    * keywords_fields (locations): Points to fields containing categorical data, tags, or keywords (in this case, geographic locations). This helps the ranker understand entity-based context.
    * content_fields (chunk): Points to the main body of text—in a RAG (Retrieval-Augmented Generation) pipeline, these are typically your document chunks. The semantic ranker reads through these fields to understand context and extract precise answers.
    * What Actually Happens When You Run This?
        * Re-Ranking Search Results: When a user asks a question, Azure AI Search first fetches an initial set of candidate documents using standard hybrid search (keyword + vector). The semantic ranker then takes those candidates and re-orders them based on true semantic relevance using the fields defined in your configuration.
        * Generating Captions and Highlights: Because the semantic ranker knows where the content and title are, it can automatically extract the most relevant sentences (captions) to display to users or feed directly into your LLM, drastically improving your RAG pipeline's accuracy.
    * In short, this code is telling Azure: "When you are evaluating how relevant a search result is, look specifically at the title for the title, locations for keywords, and chunk for the main content."

```python
# New semantic configuration
semantic_config = SemanticConfiguration(
    name="my-semantic-config",
    prioritized_fields=SemanticPrioritizedFields(
        title_field=SemanticField(field_name="title"),
        keywords_fields=[SemanticField(field_name="locations")],
        content_fields=[SemanticField(field_name="chunk")]
    )
)

# Create the semantic settings with the configuration
semantic_search = SemanticSearch(configurations=[semantic_config])
```

## 5-minimize-storage-and-costs.ipynb (prob don't really need to know too much about this so keeping this high level)
* Azure AI Search offers several approaches for reducing the size of vector indexes.
### Update the index for reduced storage
* Vector compression. Scalar quantization provides this capability
* Eliminate optional storage. If you only need vectors for queries and not in a response payload, you can drop the vector copy used for search results.