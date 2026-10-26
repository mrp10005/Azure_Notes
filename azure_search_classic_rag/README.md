# Very basic example for high level understanding
* https://github.com/Azure-Samples/azure-search-classic-rag/tree/main
* classic pattern for building RAG solutions on Azure AI Search. Classic RAG uses the original search engine pipeline instead of agentic retrieval, with no LLM integration except for at the end of the pipeline when you pass the search results to an LLM for answer formulation

### What this shows us
* Set up your development environment. Choose your models for embeddings and chat. Learn how to structure an index for conversational search.
* Set up an indexing pipeline that loads, chunks, embeds, and ingests searchable content.
* Retrieve searchable content using queries and a chat model.
* Maximize relevance by adding semantic ranker and a scoring profile.
* Minimize vector storage and costs.
### What is omitted
* No management of chat history and context. Chat history is typically stored and managed separately from your grounding data, which means extra steps and code. This exercise assumes atomic question and answers from the LLM and the default LLM experience.
* No per-user user security over results (what we refer to as "security trimming"). For more information and resources, start with Document-level access overview and make sure to review the links at the end of the article.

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