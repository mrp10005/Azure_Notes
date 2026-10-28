# Summary of How I did RAG (10/27/2026)

# End Summary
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
# Then read all my notes, then do the actual process