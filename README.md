# Index
#### LLM_Eval_and_Guardrails
* This also contains:
    * azure_search_openai_demo_rag/Evaluating_RAG_answer_quality.md
    * azure_search_openai_demo_rag/rag_eval.ipynb
    * azure_search_openai_demo_rag/rag_process_evaluator.md

# 12/3/2026:
* During my prep for my coding interview at Oliver Wyman, that I failed, Gemini asked me a question about how to ensure someone doesn't access a document they don't have access to. Its answer may be true but was a lot, so here's another answer with a cited source from someone at MSFT:
* https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/announcing-enterprise-grade-microsoft-entra-based-document-level-security-in-azu/4418584
    * 5/20/2026
    * Azure AI Search now natively supports ACL and RBAC container metadata for Microsoft Entra-based systems, enabling developers to push permissions via SDKs or REST API. Permission metadata is stored alongside text and vector data within the inde
    * At query time, Azure AI Search validates the caller’s Microsoft Entra token and applies ACLs and RBAC roles to automatically trim the result set. This helps ensure users only access authorized documents without requiring developers to write custom filter logic or manage nested group expansions.
* https://learn.microsoft.com/en-us/azure/developer/python/get-started-app-chat-document-security-trim?tabs=github-codespaces
    * Detailed but I only read the top up to "Enterprise: Required account + document filter"
# Overview for 10/30/2026 Interviews
# NOTE VERY KEY TO UNDERSTAND

## Design patterns for multitenant SaaS applications and Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-modeling-multitenant-saas-applications
### Azure AI Search concepts
* **As a search-as-a-service solution, Azure AI Search allows developers to add rich search experiences to applications without managing any infrastructure or becoming an expert in information retrieval. Data is uploaded to the service and then stored in the cloud. Using simple requests to the Azure AI Search API, the data can then be modified and searched.**
### Search services, indexes, fields, and documents
* When using Azure AI Search, one subscribes to a search service.
* As data is uploaded to Azure AI Search, it's stored in an index within the search service.
* There can be a number of indexes within a single service.
* To use the familiar concepts of databases, the search service can be likened to a database while the indexes within a service can be likened to tables within a database.
* Each index within a search service has its own schema, which is defined by a number of customizable fields.
* Data is added to an Azure AI Search index in the form of individual documents.
* Each document must be uploaded to a particular index and must fit that index's schema.
* When searching data using Azure AI Search, the full-text search queries are issued against a particular index.
* To compare these concepts to those of a database, fields can be likened to columns in a table and documents can be likened to rows.
### Modeling multitenancy with Azure AI Search
* Model 2: One service per tenant
    * Maximum level of isolation for its tenants
    * Each service has dedicated storage and throughput for handling search requests
    * Each tenant has individual ownership of API keys.
    * For applications where each tenant has a large footprint or the workload has little variability from tenant to tenant, the service-per-tenant model is an effective choice as resources aren't shared across various tenants’ workloads.
    * The service-per-tenant model is an efficient choice for applications with a global footprint, it's easy to have each tenant's service in the appropriate region.
# END NOTE VERY KEY TO UNDERSTAND

* Note: (from Gemini): Source documents and raw files are in Azure Blob Storage, the **processed search index and vector embeddings are stored internally within your Azure AI Search service instance itself (managed by the search service's own storage infrastructure, separate from your blob account).**

#### 1. API Management:
* https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities
1. Observability and Governance
    * Log prompts and completions to Azure Monitor.
    * Track token metrics per consumer in Application Insights.
    * Enable logging for LLM APIs in Azure API Management to track token usage, prompts, and completions for billing and auditing. After you enable logging, you can analyze the logs in Application Insights and use a built-in dashboard in API Management to view token consumption patterns across your AI APIs.
2. Token rate limiting and quotas
    * Limit to number of tokens based on user unique identity
    * Pre-calculation limits - So user can't input A LOT of tokens to be sent to the LLM
3. Native Scaling
    * API Management also provides built-in scaling features to help the gateway handle high volumes of requests to your AI APIs. These features include automatic or manual addition of gateway scale units and addition of regional gateways for multiregion deployments
4. Load balancer:
    * The backend load balancer supports round-robin, weighted, priority-based, and session-aware load balancing.
* Need a limit in case someone copies and pastes in a massive document, there's a nefarious actor who starts sending a lot of requests, fear that a bug could instantiate lots of LLM calls.

#### 2. AI Content Safety
* https://learn.microsoft.com/en-us/azure/ai-services/content-safety/overview
1. Used prompt shields api to ensure no attack risk in user prompt or documents
* NOTE: Could do: hate_unfairness, sexual, violence or self_harm but not applicable to us

#### 3 Setup_and_Management
1. Plan and manage costs
    * Dedicated: Provisioned capacity with fixed pricing. Serverless is in preview but probably better for us
2. Search Regions
    * We use US, East US 2, West US, west US 2, UK South and Germany West Central
        * These all cover: AI Enrichment, Semantic ranker
3. Reliability Architecture Overview
    * AI Search isn't designed as a primary data store. Instead, you use indexers to connect your search service to external data sources. An indexer crawls the source data, invokes skills that perform processing and enrichment, and populates your index with the skill outputs.
4. Resilience to transient faults
    * AI Search indexers have built-in transient fault handling.
5. Resilience to availability zone failures
    * When one zone fails, services can fail over to one of the remaining zones
6. Traffic routing between zones
    * AI Search performs automatic load balancing of all queries and writes across all of the available replicas.
7. Traffic rerouting
    * When a zone fails, AI Search detects the failure and routes requests to active replicas in the surviving zones
8. Multi-region deployments in Azure AI Search
    * Data Synchronization
        * To synchronize two or more distinct search services, you can either Push content into an index using Document - Index (REST API) or SDKs or Pull content into an index using an indexer
            * Push APIs
                * If you use the REST APIs to push content into your index, you can synchronize multiple search services by sending updates to each service whenever changes occur. Ensure that your code handles cases in which an update fails for one service but succeeds for other services.
    * Request failover and redirection
        * For redundancy at the request level, Azure provides several load-balancing options:
            1. Azure Application Gateway
                * Used to load balance between servers in a region at the application layer
9. Design patterns for multitenant SaaS applications and Azure AI Search
    * Azure AI Search concepts
        * As a search-as-a-service solution, Azure AI Search allows developers to add rich search experiences to applications without managing any infrastructure or becoming an expert in information retrieval. Data is uploaded to the service and then stored in the cloud. Using simple requests to the Azure AI Search API, the data can then be modified and searched.

#### 4. Monitoring
1. To monitor:
    * Application Insights
        * Performance:
            * HTTP requests
                * Time
                * HTTP status codes
                * Click "Drill into Samples" to see end-to-end traces of all API calls for any chat request
2. Diagnostic logging for Azure AI Search
    * Diagnostic logs provide insight into operations that occur in your Azure AI Search resource.
        * Monitors operations on the search service itself.
        * Essential for effective oversight of service operations like indexing and queries
        * View things like the average duration in miliseconds of:
            1. Indexing
            2. Query.Search
            3. Indexes.Get
            4. Indexers.Status
3. Monitor indexer status and results in Azure AI Search
    * You can monitor indexer processing in the Azure portal, or programmatically through REST calls or an Azure SDK.
    * In addition to status about the indexer itself, you can review start and end times, and detailed errors and warnings from a particular run.
    * Start and end times of indexers and the number succeeded and failed documents
    * Document specific problems: States the specific error for that document
4. Analyze performance in Azure AI Search
* Develop baseline numbers
    * In any large implementation, it's critical to do a performance benchmarking test of your Azure AI Search service before you roll it into production. You should test both the search query load that you expect, but also the expected data ingestion workloads (if possible, run both workloads simultaneously). Having benchmark numbers helps to validate the proper search tier, service configuration, and expected query latency.
    * Throttling behaviors
    * Query rates. Indexing impacts this and can slow down querrying
5. Tips for better performance
    * Only selected needed fields

## RAG evaluation
### Why we did this
1. System Evaluators: Examine the quality of the final response in your RAG workflow
    1. Relevance: Inputs: query, response, context
        * Purpose: Measures the accuracy, completeness, and direct relevance of the response to the query
    2. Groundedness: Inputs: response and context. Says wether the response was grounded in the context
        * Measures how well the generated response aligns with the given context without fabricating content (precision aspect)
2. Process Evaluator
    * Document Retrieval
        * Measures search quality metrics by comparing retrieved documents against ground truth labels
            * Fidelity: number of good documents returned out of the total number of known good documents in a dataset
3. Things that affect quality:
    * Search Step:
        * Data chunk size and overlap
        * Number of resutls returned
        * Embedding model
    * LLM:
        * System prompt
        * Model
        * Temperature
        * Max tokens
4. Automated Evaluation (for system)
    * Azure-ai-evaluation library from Azure
5. To test
    * Generate ground truth data
    * Get about 200 Q/A/source pairs
    * Make some Q/A pairs the model can't know, are uncitable and are nonsensical
6. Code Metrics
    * Latency
    * Length of response

## Steps:
1. Create the index
    * Search Index is like a table and documents are like rows in a table. Fields are like columns
    * Search index creation has two requirements
        * index: must have a unique name on the search service
        * document key: document key: unique identifier of a search document, and a search document is a collection of fields that completely describes something
            * **matter number**
            * **document key: If you're indexing from Blob Storage, the metadata storage path is often used as the document key because it uniquely identifies each blob in the container.**
    * Example of one:
        * A person name (personName) is an example
        * Each field has a name, data type, and attributes that determine usage at query time.
        * Field attributes:
            * Key: Unique identifier for documents within the index. 
            * Searchable: Full-text or vector searchable. Text fields are subject to lexical analysis such as word-breaking during indexing.
        ![index_schema](RAG_Notes/images/index_schema.png "index_schema")
    1. Create an index
        * Include fields like: parent_id, title, Person/Location/Organization, chunk_id, chunk, text_vector
    2. Configure the vector search configuration 
        * Includes:
            * VectorSearch: HNSW
            * Embedding model
    3. Semantic config and semantic search
2. Create a data source connection to PDFs in Azure Blob Storage.
* NOTE: It goes Account --> Containers --> and containers contain Blobs
* We add the matter number to each blob and that's used as the key field in the index
3. Crete the skillset
    1. In this section, you create a **skillset** that calls a built-in skill to **chunk** your content and an **embedding skill** to create vector representations of the chunks. The **skillset is executed during indexing in a later section.**
    2. Call a built-in skill to chunk your content
        * For built-in data chunking, Azure AI Search offers the Text Split skill and Azure Content Understanding skill. The Text Split skill breaks text into sentences or pages of a particular length, while the Azure Content Understanding skill performs semantic, layout-aware chunking that respects paragraph boundaries.
        * **Use Create Skillset (It's an API) to define a skillset.**
    3. Call an embedding skill to vectorize chunks
        * To vectorize your chunked content, the skillset needs an embedding skill that points to a supported embedding model.
        * If you're using the Azure OpenAI Embedding skill, set dimensions to the number of embeddings generated by your embedding model.
        * **It then says to create a skillset, select "Send request"**
    4. Create a vector index and add a Vectorizer to the index
4. (idk if this goes here) Choose hybrid, vector or text search
* Note: They're doing hybrid: a keyword search on "query", with text-to-vector conversion for "vector_query". The vector query finds 50 nearest neighbor matches in the search index
```python
query="What's the NASA earth book about?"
vector_query = VectorizableTextQuery(text=query, k_nearest_neighbors=50, fields="text_vector")
```
5. Create a new indexer and load the index
    * Indexers are the component that sets all of the processes in motion. It drives the pipeline.
    * **In this step, create and run the indexer to retrieve the data from Blob storage, execute the skills, including chunking and vectorization, and load the index.**
    * Stages
        1. Document Cracking: Open files and extract content
        2. Field Mappings: Associate the content of source field to a destination field in a search index.
        3. Skillset Execution: Where enrichment occurs
        4. Output field mappings:
            * If you include a skillset, you'll need to specify output field mappings in the indexer definition.
            * **Output field mappings associate the content of an internal enriched document (skill outputs) to destination fields in the index. Unlike field mappings, which are considered optional, an output field mapping is required for any transformed content that should be in the index.**
        5. Push to index
![indexer_1](Azure_AI_Search/images/indexer_1.png "indexer_1")
6. Now I can query like a traditional RAG application
    * **NOTE:**
        * Relevance in Azure AI Search
            * https://learn.microsoft.com/en-us/azure/search/search-relevance-overview
            * Strategies for highly relevant results
                1. Hybrid search with semantic ranker
                    * Hybrid search (classic) delivers relevance by combining the precision of keyword queries and the semantic similarity of vector queries in a search request targeting a single index. Keyword search operates over a verbatim query. Vector search runs an identical query using a vectorized version of the same string. The queries execute in parallel, looking for precise and semantically similar matches. Results are merged, ranked, and then rescored using a semantic ranker that promotes the most relevant matches. Using keyword and vector search together offsets the weaknesses of each approach as a standalone solution. **Semantic ranker is an extra component that contributes to a better outcome.**
7. Monitor and Evaluate



# Summary of How I did RAG (10/27/2026)

# End Summary
___
___
# NOTE VERY KEY TO UNDERSTAND

## Design patterns for multitenant SaaS applications and Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-modeling-multitenant-saas-applications
### Azure AI Search concepts
* **As a search-as-a-service solution, Azure AI Search allows developers to add rich search experiences to applications without managing any infrastructure or becoming an expert in information retrieval. Data is uploaded to the service and then stored in the cloud. Using simple requests to the Azure AI Search API, the data can then be modified and searched.**
### Search services, indexes, fields, and documents
* When using Azure AI Search, one subscribes to a search service.
* As data is uploaded to Azure AI Search, it's stored in an index within the search service.
* There can be a number of indexes within a single service.
* To use the familiar concepts of databases, the search service can be likened to a database while the indexes within a service can be likened to tables within a database.
* Each index within a search service has its own schema, which is defined by a number of customizable fields.
* Data is added to an Azure AI Search index in the form of individual documents.
* Each document must be uploaded to a particular index and must fit that index's schema.
* When searching data using Azure AI Search, the full-text search queries are issued against a particular index.
* To compare these concepts to those of a database, fields can be likened to columns in a table and documents can be likened to rows.
### Modeling multitenancy with Azure AI Search
* Model 2: One service per tenant
    * Maximum level of isolation for its tenants
    * Each service has dedicated storage and throughput for handling search requests
    * Each tenant has individual ownership of API keys.
    * For applications where each tenant has a large footprint or the workload has little variability from tenant to tenant, the service-per-tenant model is an effective choice as resources aren't shared across various tenants’ workloads.
    * The service-per-tenant model is an efficient choice for applications with a global footprint, it's easy to have each tenant's service in the appropriate region.
# END NOTE VERY KEY TO UNDERSTAND
___
___


# How I Did RAG In Depth
* Note: (from Gemini): Source documents and raw files are in Azure Blob Storage, the **processed search index and vector embeddings are stored internally within your Azure AI Search service instance itself (managed by the search service's own storage infrastructure, separate from your blob account).**

* Azure AI Search has the concepts of search services, indexes, documents, indexers, data sources, skillsets, and synonym maps.
    * A search service hosts index, indexers, data sources, skillsets, and synonym maps as top-level objects.
    * A search index provides persistent storage of search documents. Search documents are your data, articulated as a collection of fields, loaded from external sources and pushed to an index to make it searchable.
    * A search indexer adds automation, reading data in native formats and serializing it into JSON.
    * An indexer has a data source and points to an index.
    * An indexer might also have a skillset that adds AI enrichment and integrated vectorization to the indexing pipeline. Skillsets are always attached to an indexer. They invoke machine learning to extract or chunk text, vectorize content, infer features, or add structure to content for improved indexing by a search service.

___
___



## 1. API Management:
* https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities
### Why we did this
1. Observability and Governance
    * Log prompts and completions to Azure Monitor.
    * Track token metrics per consumer in Application Insights.
    * Enable logging for LLM APIs in Azure API Management to track token usage, prompts, and completions for billing and auditing. After you enable logging, you can analyze the logs in Application Insights and use a built-in dashboard in API Management to view token consumption patterns across your AI APIs.
2. Token rate limiting and quotas
    * Limit to number of tokens based on user unique identity
    * Pre-calculation limits - So user can't input A LOT of tokens to be sent to the LLM
3. Native Scaling
    * API Management also provides built-in scaling features to help the gateway handle high volumes of requests to your AI APIs. These features include automatic or manual addition of gateway scale units and addition of regional gateways for multiregion deployments
4. Load balancer:
    * The backend load balancer supports round-robin, weighted, priority-based, and session-aware load balancing.
* Need a limit in case someone copies and pastes in a massive document, there's a nefarious actor who starts sending a lot of requests, fear that a bug could instantiate lots of LLM calls.
* Our application is not agentic so the risk is minimal but still there
* 10/27/2026: In my resume I said: Azure APIM AI Gateway for token 
and request rate limits
### Scalability and performance
#### Token rate limiting and quotas
* Configure a token limit policy on your LLM APIs to manage and enforce limits per API consumer based on the usage of AI service tokens. By using this policy, you can set a TPM limit or a token quota over a specified period, such as hourly, daily, weekly, monthly, or yearly.
* This policy provides flexibility to assign token-based limits on any counter key, such as subscription key, originating IP address, or an arbitrary key defined through a policy expression.
* The policy also enables precalculation of prompt tokens on the Azure API Management side, minimizing unnecessary requests to the AI service backend if the prompt already exceeds the limit.
* The following basic example demonstrates how to set a TPM limit of 500 per subscription key:

```python
<llm-token-limit counter-key="@(context.Subscription.Id)" 
    tokens-per-minute="500" estimate-prompt-tokens="false" remaining-tokens-variable-name="remainingTokens">
</llm-token-limit>
```

#### Semantic Caching
* **NOTE: We don't have this set up but it would reduce costs** 
* Semantic caching is a technique that improves the performance of LLM APIs by caching the results (completions) of previous prompts and reusing them by comparing the vector proximity of the prompt to prior requests

#### Native scaling features in API Management
* API Management also provides built-in scaling features to help the gateway handle high volumes of requests to your AI APIs. These features include automatic or manual addition of gateway scale units and addition of regional gateways for multiregion deployments.

### Security and safety
* Apply policies to automatically moderate LLM prompts by using Azure AI Content Safety.

### Resiliency: Load balancer
* The backend load balancer supports round-robin, weighted, priority-based, and session-aware load balancing.

### Observability and governance
* Log prompts and completions to Azure Monitor.
* Track token metrics per consumer in Application Insights.
* View the built-in monitoring dashboard.
* Configure policies with custom expressions.
* Manage token quotas across applications.
* You can emit token metrics by using the llm-emit-token-metric policy and add custom dimensions you can use to filter the metric in Azure Monitor. 

```python
<llm-emit-token-metric namespace="llm-metrics">
    <dimension name="Client IP" value="@(context.Request.IpAddress)" />
    <dimension name="API ID" value="@(context.Api.Id)" />
    <dimension name="User ID" value="@(context.Request.Headers.GetValueOrDefault("x-user-id", "N/A"))" />
</llm-emit-token-metric>
```

* Enable logging for LLM APIs in Azure API Management to track token usage, prompts, and completions for billing and auditing. After you enable logging, you can analyze the logs in Application Insights and use a built-in dashboard in API Management to view token consumption patterns across your AI APIs.

![application_insights](images/application_insights.png "application_insights")

___
___

## 2. AI Content Safety
* https://learn.microsoft.com/en-us/azure/ai-services/content-safety/overview
### Why we did this
1. Used prompt shields api to ensure no attack risk in user prompt or documents
* NOTE: Could do: hate_unfairness, sexual, violence or self_harm but not applicable to us
### Content moderation features
#### AI safety and prompt protection
* Prompt Shields: Scans text for the risk of a User input attack on a Large Language Model.
##### Quickstart: Detect prompt attacks with Prompt Shields
* https://learn.microsoft.com/en-us/azure/ai-services/content-safety/quickstart-jailbreak?pivots=programming-language-rest
* REST API
* Provide text to be analyzed for user prompt attacks in the userPrompt field and text to be analyzed for document attacks in the documents array
* Azure AI Content Safety doesn't independently verify the submitted content's provenance; customers define provenance through their integration and can interpret results in that application context.
* API returns a Boolean attackDetected result for the userPrompt value and for each supplied document. 
* Document attacks are injected instructions in document content, not harmful document content generally. 
* Ex:
* Basic Prompt Shields API call looks like:
```python
curl --location --request POST '<endpoint>/contentsafety/text:shieldPrompt?api-version=2024-09-01' \
--header 'Ocp-Apim-Subscription-Key: <your_subscription_key>' \
--header 'Content-Type: application/json' \
--data-raw '{
  "userPrompt": "Your input text here",
  "documents": ["Document text to analyze"]
}'
```

* Below illustrates the response structure. The attackDetected values depend on the submitted content:
```python
{
  "userPromptAnalysis": { "attackDetected": true },
  "documentsAnalysis": [{ "attackDetected": false }]
}
```

## 3 Setup_and_Management
### Why we did this
1. Plan and manage costs
    * Dedicated: Provisioned capacity with fixed pricing. Serverless is in preview but probably better for us
2. Search Regions
    * We use US, East US 2, West US, west US 2, UK South and Germany West Central
        * These all cover: AI Enrichment, Semantic ranker
3. Reliability Architecture Overview
    * AI Search isn't designed as a primary data store. Instead, you use indexers to connect your search service to external data sources. An indexer crawls the source data, invokes skills that perform processing and enrichment, and populates your index with the skill outputs.
4. Resilience to transient faults
    * AI Search indexers have built-in transient fault handling.
5. Resilience to availability zone failures
    * When one zone fails, services can fail over to one of the remaining zones
6. Traffic routing between zones
    * AI Search performs automatic load balancing of all queries and writes across all of the available replicas.
7. Traffic rerouting
    * When a zone fails, AI Search detects the failure and routes requests to active replicas in the surviving zones
8. Multi-region deployments in Azure AI Search
    * Data Synchronization
        * To synchronize two or more distinct search services, you can either Push content into an index using Document - Index (REST API) or SDKs or Pull content into an index using an indexer
            * Push APIs
                * If you use the REST APIs to push content into your index, you can synchronize multiple search services by sending updates to each service whenever changes occur. Ensure that your code handles cases in which an update fails for one service but succeeds for other services.
    * Request failover and redirection
        * For redundancy at the request level, Azure provides several load-balancing options:
            1. Azure Application Gateway
                * Used to load balance between servers in a region at the application layer
9. Design patterns for multitenant SaaS applications and Azure AI Search
    * Azure AI Search concepts
        * As a search-as-a-service solution, Azure AI Search allows developers to add rich search experiences to applications without managing any infrastructure or becoming an expert in information retrieval. Data is uploaded to the service and then stored in the cloud. Using simple requests to the Azure AI Search API, the data can then be modified and searched.
### Plan and manage costs of an Azure AI Search service
* https://learn.microsoft.com/en-us/azure/search/search-sku-manage-costs
* Dedicated: Provisioned capacity with fixed pricing. Serverless is in preview but probably better for us
### Azure AI Search regions list
* We use US, East US 2, West US, west US 2, UK South and Germany West Central
    * These all cover: AI Enrichment, Semantic ranker
### Reliability in Azure AI Search
* Reliability Architecture Overview
    * AI Search isn't designed as a primary data store. Instead, you use indexers to connect your search service to external data sources. An indexer crawls the source data, invokes skills that perform processing and enrichment, and populates your index with the skill outputs.
    * You also configure the number of replicas for your service. In AI Search, a replica is a copy of your service's search engine. You can think of a replica as representing a single virtual machine (VM). Each search service can have between 1 and 12 replicas.
* Resilience to transient faults
    * AI Search indexers have built-in transient fault handling. If a data source is briefly unavailable, the indexer is designed to recover and retry. It uses change tracking to resume indexing from the last successfully indexed document.
* Resilience to availability zone failures
    * Availability zones are physically separate groups of datacenters within an Azure region. When one zone fails, services can fail over to one of the remaining zones
* Behavior when all zones are healthy
    * Traffic routing between zones: AI Search performs automatic load balancing of all queries and writes across all of the available replicas.
* Behavior during a zone failure
    * Traffic rerouting: When a zone fails, AI Search detects the failure and routes requests to active replicas in the surviving zones.
### Multi-region deployments in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-multi-region?tabs=push-apis%2Capplication-gateway
* Why use multiple regions?
    * Resiliency to region outages
* Data Synchronization
    * To synchronize two or more distinct search services, you can either Push content into an index using Document - Index (REST API) or SDKs or Pull content into an index using an indexer
        * Push APIs
            * If you use the REST APIs to push content into your index, you can synchronize multiple search services by sending updates to each service whenever changes occur. Ensure that your code handles cases in which an update fails for one service but succeeds for other services.
* Request failover and redirection
    * For redundancy at the request level, Azure provides several load-balancing options:
        1. Azure Application Gateway
            * Used to load balance between servers in a region at the application layer
        2. Traffic Manager
            * If one service goes down, the client fails, and Traffic Manager redirects to the remaining client.
### Design patterns for multitenant SaaS applications and Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-modeling-multitenant-saas-applications
* A multitenant application is one that provides the same services and capabilities to any number of tenants who can't see or share the data of any other tenant. This article discusses tenant isolation strategies for multitenant applications built with Azure AI Search.
* Azure AI Search concepts
    * **As a search-as-a-service solution, Azure AI Search allows developers to add rich search experiences to applications without managing any infrastructure or becoming an expert in information retrieval. Data is uploaded to the service and then stored in the cloud. Using simple requests to the Azure AI Search API, the data can then be modified and searched.**
* Scalability
    * Any Azure AI Search service in the Standard pricing tier can scale in two dimensions: storage and availability.
        * **Partitions** can be added to increase the storage of a search service.
        * **Replicas** can be added to a service to increase the throughput of requests that a search service can handle.
### Manage your Azure AI Search service using REST APIs
* https://learn.microsoft.com/en-us/azure/search/search-manage-rest
    * This article discusses:
        * Create or update a service
        * and more
___
___

## 4. Monitoring
### Why we did this
1. To monitor:
    * Application Insights
        * Performance:
            * HTTP requests
                * Time
                * HTTP status codes
                * Click "Drill into Samples" to see end-to-end traces of all API calls for any chat request
2. Diagnostic logging for Azure AI Search
    * Diagnostic logs provide insight into operations that occur in your Azure AI Search resource.
        * Monitors operations on the search service itself.
        * Essential for effective oversight of service operations like indexing and queries
        * View things like the average duration in miliseconds of:
            1. Indexing
            2. Query.Search
            3. Indexes.Get
            4. Indexers.Status
3. Monitor indexer status and results in Azure AI Search
    * You can monitor indexer processing in the Azure portal, or programmatically through REST calls or an Azure SDK.
    * In addition to status about the indexer itself, you can review start and end times, and detailed errors and warnings from a particular run.
    * Start and end times of indexers and the number succeeded and failed documents
    * Document specific problems: States the specific error for that document
4. Analyze performance in Azure AI Search
* Develop baseline numbers
    * In any large implementation, it's critical to do a performance benchmarking test of your Azure AI Search service before you roll it into production. You should test both the search query load that you expect, but also the expected data ingestion workloads (if possible, run both workloads simultaneously). Having benchmark numbers helps to validate the proper search tier, service configuration, and expected query latency.
    * Throttling behaviors
    * Query rates. Indexing impacts this and can slow down querrying
5. Tips for better performance
    * Only selected needed fields
### Performance
* https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/monitoring.md#dashboard
* To see the performance data, go to the Application Insights resource in your resource group, click on the "Investigate -> Performance" blade and navigate to any HTTP request to see the timing data. To inspect the performance of chat requests, use the "Drill into Samples" button to see end-to-end traces of all the API calls made for any chat request:
* It shows each requests timestamp, duration, response code. Can't see what they actually input

![performance](Azure_AI_Search/images/performance.png "performance")

### Configure diagnostic logging for Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-monitor-enable-logging
    * Diagnostic logs provide insight into operations that occur in your Azure AI Search resource.
        * Monitors operations on the search service itself.
        * Essential for effective oversight of service operations like indexing and queries.
    * Activity Logs track operations performed on Azure resources at the subscription level, known as the control plane
    * Enable diagnostic logging
        * Under Logs, choose a category:
            * Audit logs capture user or app interactions with data or the settings of the service, but don't include user or groups identities.
            * Operation logs capture information about operations on a search service.
            * allLogs collect everything.
        * For a destination, we recommend Send to Log Analytics workspace so that you can run Kusto queries against the data. Provide an existing Log Analytics workspace to store your logs
    * View logs in Log Analytics aka Azure Monitor Logs.
        * Can also create alerts
        1. Under Monitoring, select Logs. Query hub opens by default. You can try the available queries, or close the hub and open a query window in KQL mode to run queries written in the Kusto Query Language (KQL).

        ![kql](Azure_AI_Search/images/kql.png "kql")

        2. In a query window, you can run Kusto queries against your logs.

        ![kusto_query](Azure_AI_Search/images/kusto_query.png "kusto_query")

### Monitor indexer status and results in Azure AI Search (**IMPORTANT**)
* https://learn.microsoft.com/en-us/azure/search/search-monitor-indexers
* You can monitor indexer processing in the Azure portal, or programmatically through REST calls or an Azure SDK.
* In addition to status about the indexer itself, you can review start and end times, and detailed errors and warnings from a particular run.
#### Monitor using Azure portal
* Note: Indexers processing lots of data can restart but then immediately pick up where they left off

![azure_portal_monitor_indexers](Azure_AI_Search/images/azure_portal_monitor_indexers.png "azure_portal_monitor_indexers")

* To see detailed logs for a specific run, select the run’s Status value (for example, Failed), and then select "Download as CSV".

* Below image, Indexer summary chart displays a graph of the number of documents processed in its most recent runs.
![azure_portal_monitor_indexers_specific_run](Azure_AI_Search/images/azure_portal_monitor_indexers_specific_run.png "azure_portal_monitor_indexers_specific_run")

* Below image, Execution details. Includes start and end times and any errors and warning that occurred

![azure_portal_monitor_indexers_specific_run_execution_details](Azure_AI_Search/images/azure_portal_monitor_indexers_specific_run_execution_details.png "azure_portal_monitor_indexers_specific_run_execution_details")

* Document specific problems, they're listed in the Errors and Warning field

![azure_portal_monitor_indexers_specific_run_errors_and_warnings](Azure_AI_Search/images/azure_portal_monitor_indexers_specific_run_errors_and_warnings.png "azure_portal_monitor_indexers_specific_run_errors_and_warnings")

#### Monitor with Azure Monitoring Metrics
( Azure AI Search is a monitored resource in Azure Monitor, which means that you can use Metrics Explorer to see basic metrics about the number of indexer-processed documents and skill invocations. These metrics can be used to monitor indexer progress and set up alerts.)

* Below shows the number of documents processed by indexers within a service over an hour, split up by indexer name.

![azure_monitoring_metrics_indexers](Azure_AI_Search/images/azure_monitoring_metrics_indexers.png "azure_monitoring_metrics_indexers")

* Image below shows number of skill invocations over the same hour interval.

![azure_monitoring_metrics_skill_invocations](Azure_AI_Search/images/azure_monitoring_metrics_skill_invocations.png "azure_monitoring_metrics_skill_invocations")

### Azure AI Search monitoring data reference
* https://learn.microsoft.com/en-us/azure/search/monitor-azure-cognitive-search-data-reference

* This article contains all the monitoring reference information for this service.

#### Metrics
* This section lists all the automatically collected platform metrics for this service
* Note: All the below has Rest APIs
* Indexer Processed Files (bytes): Total bytes of source data processed by indexers from file-based datasource (e.g. Blob, ADLS Gen2, File, SharePoint, OneLake)
* Document processed count: Number of documents processed
* Storage Usage: Storage usage (text + vector) for the search service by index
* Vector Storage usage: Vector storage usage for the search service by index
* Compute units used: Compute units consumed by search service operations and index warm windows, in micro-CU-hours (divide the total by 1,000,000 to get CU-hours). Status filter is deprecated.
* Search Latency: Average search latency for the search service. Search latency indicates how long a query takes to complete
* Search queries per second: Search queries per second for the search service
* Skill execution invocation count: Number of skill executions
* Throttled search queries percentage: Percentage of search queries that were throttled for the search service

### Analyze performance in Azure AI Search (**IMPORTANT TO GET BASELINE NUMBERS)
* https://learn.microsoft.com/en-us/azure/search/search-performance-analysis

* **NOTE: You run these queries in Azure portal (i believe - see above screenshots to confirm)**

#### **Develop baseline numbers**
* **In any large implementation, it's critical to do a performance benchmarking test of your Azure AI Search service before you roll it into production. You should test both the search query load that you expect, but also the expected data ingestion workloads (if possible, run both workloads simultaneously). Having benchmark numbers helps to validate the proper search tier, service configuration, and expected query latency.**

#### **Use resource logging**
* The most important diagnostic tool at an administrator's disposal is resource logging. Resource logging is the collection of operational data and metrics about your search service. Resource logging is enabled through Azure Monitor. 

##### Throttling behaviors
* Throttling occurs when the search service is at capacity. Throttling can occur during queries or indexing. From the client side, an API call results in a 503 HTTP response when it has been throttled. During indexing, there's also the possibility of receiving a 207 HTTP response, which indicates that one or more items failed to index. This error is an indicator that the search service is getting close to capacity.
* **You can exampine things by writing a Kusto query**

##### Query rates

##### Impact of indexing on queries
* An important factor to consider when looking at performance is that indexing uses the same resources as search queries. If you're indexing a large amount of content, you can expect to see latency grow as the service tries to accommodate both workloads.

### Tips for better performance in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-performance-tips

### Index Size and Schema
##### Be selective in field attribution
* Only select needed fields
* Degradation of indexing performance due to the extra work required to process the content in the field, and then store it within the search inverted index (set the "searchable" attribute only on fields that contain searchable content).
##### **Query design**
* Number of searchable fields. Each additional searchable field results in
* Limit high cardinality fields. A high cardinality field refers to a facetable or filterable field that has a significant number of unique values,

___
___
## RAG evaluation
### Why we did this
1. System Evaluators: Examine the quality of the final response in your RAG workflow
    1. Relevance: Inputs: query, response, context
        * Purpose: Measures the accuracy, completeness, and direct relevance of the response to the query
    2. Groundedness: Inputs: response and context. Says wether the response was grounded in the context
        * Measures how well the generated response aligns with the given context without fabricating content (precision aspect)
2. Process Evaluator
    * Document Retrieval
        * Measures search quality metrics by comparing retrieved documents against ground truth labels
            * Fidelity: number of good documents returned out of the total number of known good documents in a dataset
3. Things that affect quality:
    * Search Step:
        * Data chunk size and overlap
        * Number of resutls returned
        * Embedding model
    * LLM:
        * System prompt
        * Model
        * Temperature
        * Max tokens
4. Automated Evaluation (for system)
    * Azure-ai-evaluation library from Azure
5. To test
    * Generate ground truth data
    * Get about 200 Q/A/source pairs
    * Make some Q/A pairs the model can't know, are uncitable and are nonsensical
6. Code Metrics
    * Latency
    * Length of response
* azure_search_openai_demo_rag/rag_eval.ipynb: very good. Has azure.ai.evaluation
* azure_search_openai_demo_rag/Evaluating_RAG_answer_quality.md: has some good things
* azure_search_openai_demo_rag/rag_process_evaluator.md: has some very specific things so need this
* Evaluate_RAG_in_Fabric.md: good
#### System Evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators
* **System evaluation examines the quality of the final response in your RAG workflow.**
##### Groundedness
* Purpose: Measures how well the generated response aligns with the given context without fabricating content (precision aspect)
##### Relevance
* Purpose: Measures the accuracy, completeness, and direct relevance of the response to the query

### RAGChat: Evaluating RAG answer quality
* https://www.youtube.com/watch?v=lyCLu53fb3g

### What affects the quality?
* **NOTE: To Evaluate: Keep the seed constant and change other settings**
#### Search Step
1. Search engine (ie. Azure AI Search)
2. Search query cleaning
3. search options (hybrid, vector, reranker)
4. Additional search options
5. Data chunk size and overlap
6. Number of results returned (top N)
7. Embedding model
#### LLM
1. System prompt
2. Language
3. Message history
4. Model (i.e. GPT 3.5)
5. Temperature
6. Max tokens

### Automated Evaluation
* Azure-ai-evaluation (python)
* RAGAS
* DeepEval
#### Azure-ai-evaluation
* How it's done: LLM at a Judge (rag_eval.ipynb)
    1. Connect to openAI
    2. Connect to Azure Search
    3. uery query to search index --> we get sources
    4. We ask LLM to answer based off sources
    5. We get a response with citations
    * Now we have user Query, response and sources (chunks)
    * Now we can evaluate. She said these are the best.
        * Relevance: Inputs: query, response, context
        * Groundedness: Inputs: response and context. Says wether the response was grounded in the context
    * Scores b/n 1 and 5 and reason (from LLM). 5 is best

```python
import os

from azure.ai.evaluation import AzureOpenAIModelConfiguration, GroundednessEvaluator, RelevanceEvaluator

model_config: AzureOpenAIModelConfiguration = {
    "azure_endpoint": f"https://{AZURE_OPENAI_SERVICE}.openai.azure.com",
    "azure_deployment": os.environ.get("AZURE_OPENAI_DEPLOYMENT_NAME"),
}

relevance_eval = RelevanceEvaluator(model_config)
groundedness_eval = GroundednessEvaluator(model_config)

relevance_score = relevance_eval(
    query=user_question,
    response=answer,
    context=sources,
)
print(relevance_score)

# If you see NaN, make sure you're using a GPT-4 level model
groundedness_score = groundedness_eval(
    response=answer,
    context=sources,
)
print(groundedness_score)
```

##### Bulk Evaluation
* Can say once a week run code from the python sdk
* If you specify an AI project you get the results in Foundry

![bulk_evaluator](azure_search_openai_demo_rag/images/bulk_evaluator.png "bulk_evaluator")

### RAG Chat app Evaluation Flow
* https://github.com/Azure-Samples/ai-rag-chat-evaluator

#### Generating Ground Truth Data
* In order to evaluate new answers, they must be compared to "ground truth" answers: the ideal answer for a particular question
* Recommended to come up with 200 QA paris if possible

#### Running an evaluation
* We provide a script that loads in the current azd environment's variables, installs the requirements for the evaluation, and runs the evaluation against the local app

#### Specifying the evaluate metrics
* The evaluate command will use the metrics specified in the requested_metrics field of the config JSON. Some of those metrics are built-in to the evaluation SDK
* Built in Metrics: These metrics are calculated by sending a call to the GPT model, asking it to provide a 1-5 rating, and storing that rating. (only for English because that's what the model has for internal prompts)
    * **gpt_relevance**: assesses the ability of answers to capture the key points of the context.
    * **gpt_groundedness**: assesses the correspondence between claims in an AI-generated answer and the source context, making sure that these claims are substantiated by the context.
    * **f1_score** Measures the ratio of the number of shared words between the model generation and the ground truth answers.

##### Code Metrics
* These metrics are calculated with some local code based on the results of the chat app, and do not require a call to the GPT model.
    * latency: The time it takes for the chat app to generate an answer, in seconds.
    * length: The length of the generated answer, in characters.
    * has_citation: Whether the answer contains a correctly formatted citation to a source document, assuming citations are in square brackets.
    * citation_match: Whether the answer contains at least all of the citations that were in the ground truth answer.

#### Measuring app's ability to say "I don't know"
* Model needs to say "I don't know?"
* Unknowable: Questions that are related to the sources but not actually in them (and not public knowledge).
* Uncitable: Questions whose answers are well known to the LLM from its training data, but are not in the sources. There are two flavors of these:
    * Related: Similar topics to sources, so LLM will be particularly tempted to think the sources know.
    * Unrelated: Completely unrelated to sources, so LLM shouldn’t be as tempted to think the sources know.
* Nonsensical: Questions that are non-questions, that a human would scratch their head at and ask for clarification.

#### Viewing the results
* They have things saved as json. I can say we stored a dataframe to MSFT Fabric.

#### Improving the app's ability to say "I don't know"
1. Adjust the prompt to encourage the model to say "I don't know" more often. 
2. Diff LLM
3. Adjust temperator parameter of LLM

### Process Evaluator
#### Document Retrieval
* use when: Retrieval quality is a bottleneck, and you have query relevance labels (ground truth) for precise search quality metrics for debugging and parameter optimization
* purpose: Measures search quality metrics by comparing retrieved documents against ground truth labels
* output:
    * Fidelity: How well the top n retrieved chunks reflect the content for a given query: number of good documents returned out of the total number of known good documents in a dataset
    * NDCG: How good are the rankings to an ideal order where all relevant items are at the top of the list
    * XDCG: How good the results are in the top-k documents regardless of scoring of other index documents