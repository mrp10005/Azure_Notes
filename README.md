# Summary of How I did RAG (10/27/2026)

# End Summary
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

# To do: look through: Azure_AI_Search/Setup_and_Management.md
## 3 Setup_and_Management
### Plan and manage costs of an Azure AI Search service
* https://learn.microsoft.com/en-us/azure/search/search-sku-manage-costs
* Dedicated: Provisioned capacity with fixed pricing. Serverless is in preview but probably better for us
### Azure AI Search regions list
* We use US, East US 2, West US, west US 2, UK South and Germany West Central
    * These all ovver: AI Enrichment, Semantic ranker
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

## 3. Monitoring
### Why we did this
1. To monitor:
    * Application Insights
        * Performance:
            * HTTP requests
                * Time
                * HTTP status codes
                * Click "Drill into Samples" to see end-to-end traces of all API calls for any chat request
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
___

# Then read all my notes, then do the actual process