## Create an Azure AI Search service in the Azure portal
* https://learn.microsoft.com/en-us/azure/search/search-create-service-portal
* This article focuses on creating the underlying search service.
### How to Create a search service through the Azure Portal
#### Before You Start
* Decide on the following properties
    * Name: Becomes part of the URL endpoint. The name must be unique and follow naming rules.
    * Region: Determines data residency and availability of certain features. For example, semantic ranker and Azure AI integration have region requirements. Choose a region that supports the features you need.

## Configure your Azure AI Search service in the Azure portal
* https://learn.microsoft.com/en-us/azure/search/search-manage
* Configuring your new Azure AI Search service involves several tasks to optimize security, access, and performance.
* After you create a search service, we recommend that you:
    * Configure role-based access
    * Configure a managed identity
    * Configure network security
    * Check capacity and understand billing
    * Enable diagnostic logging
    * Provide connection information to developers
* Enable diagnostic logging
    * **Notes on this because in my resume I talked about MLOps**
    * Configure diagnostic logging for Azure AI Search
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

                ![kql](images/kql.png "kql")

                2. In a query window, you can run Kusto queries against your logs.

                ![kusto_query](images/kusto_query.png "kusto_query")
    * Diagnostic Settings in Azure Monitor
        * https://learn.microsoft.com/en-us/azure/azure-monitor/data-collection/diagnostic-settings?tabs=portal
            * You can use diagnostic settings in Azure Monitor to collect resource logs and to send platform metrics and the activity log to various destinations. Create a separate diagnostic setting for each resource that you want to collect data from. 
            * How to route platform logs using diagnostic settings
            * Platform logs can be sent to one or more of three destinations
                1. Log analytics aka azure monitor logs (see above)
                2. Azure storage: Archive logs for audit, offline analysis or backup
                3. Event Hub
            * Configure diagnostic settings with Azure Portal
                1. He's using Cosmos DB

                ![diagnostic_settings_1](images/diagnostic_settings_1.png "diagnostic_settings_1")

                2. He clicked the link in the image below

                ![diagnostic_settings_2](images/diagnostic_settings_2.png "diagnostic_settings_2")

                3. Below he then scrolled down to the monitoring section

                ![diagnostic_settings_3](images/diagnostic_settings_3.png "diagnostic_settings_3")

                4. He clicked "Diagnostic settings" where a list of 5 diagnostic settings are supported

                ![diagnostic_settings_4](images/diagnostic_settings_4.png "diagnostic_settings_4")

                5. He clicked add diagnostic settings. Then he named it Audit. The list here varies by the resource type (so he's using CosmosDB it may be different for others). He clicked "Archive to a storage account". Leaving Retention (days) to 0 means you have to delete it

                ![diagnostic_settings_5](images/diagnostic_settings_5.png "diagnostic_settings_5")

                6. He saved then returned to the monitoring section of his cosmos db blade (idk what that is). He then clicked "logs"

                ![diagnostic_settings_6](images/diagnostic_settings_6.png "diagnostic_settings_6")

                7. Presented with various log analytics. It's already scoped for the resource type

                ![diagnostic_settings_7](images/diagnostic_settings_7.png "diagnostic_settings_7")

                8. He selected "Consumed RU/s in last 24 hours". It shows the below. Doesn't say the type of operation resonsible or APIs used though

                ![diagnostic_settings_8](images/diagnostic_settings_8.png "diagnostic_settings_8")

                9. He then chose another Option (he clicked on on the left)

                ![diagnostic_settings_9](images/diagnostic_settings_9.png "diagnostic_settings_9")

## Plan and manage costs of an Azure AI Search service
* https://learn.microsoft.com/en-us/azure/search/search-sku-manage-costs
* Azure AI Search is available in two pricing models:
1. Dedicated: Provisioned capacity with fixed pricing. You select a service tier and you're billed per hour based on Search Units (SUs). Best for steady, predictable, high-utilization workloads.
2. Serverless (preview): Consumption-based pricing measured by Compute Units per hour (CU/hr) and per-GB/month for indexed storage. Best for infrequent, bursty, or highly variable workloads.

## Choose a pricing model and service tier in Azure AI Search
* Both models provide the same core search features (with a few minor exceptions for the Serverless preview noted below). The primary difference is pricing and scale behavior, not capabilities.
* When you create a search service, you must choose a pricing model and service tier. Azure AI Search offers two pricing models, each suited to different workload patterns, with associated service tiers that determine capacity and features:
1. Dedicated: Best for: Steady, predictable, high-utilization workloads
2. Serverless (preview): Best for: Infrequent, bursty, or highly variable workloads

## Service limits in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-limits-quotas-capacity
* Maximum limits on storage, workloads, and quantities of indexes and other objects depend on the pricing model of your Azure AI Search service.
* Azure AI Search supports two pricing models, each with associated service tiers. The tier you select impacts the service limits outlined in this guidance.

## Estimate and manage capacity of a search service
1. Dedicated: Plan capacity by sizing replicas and partitions and selecting a service tier.
    * Pre-provision capacity directly by using replicas and partitions.
    * Estimate required storage (partitions) and required throughput (replicas).
    * Choose a service tier to provision the capacity needed based on expected peak demand.
2. Serverless (preview): The service automatically manages capacity based on usage and service limits. You don't need to pre-provision capacity. Instead, optimize your workload efficiency to manage cost.
    * Capacity automatically scales with demand (can scale to zero when idle).
    * You're billed based on actual usage as measured by Compute Units (CUs) and storage.

## Azure AI Search regions list
* East US and East US 2:
    * Offers:
        * AI Enrichment
        * Agentic Retrieval
        * Semantic ranker
        * Availability zones
        * Query rewrite
* West US
    * Offers:
        * AI Enrichment
        * Agentic Retrieval
        * Semantic ranker
        * Serverless
        * Query rewrite
* West US 2 and 3
    * Offers:
        * AI Enrichment
        * Agentic Retrieval
        * Semantic ranker
        * Availability zones
        * Serverless
        * Query rewrite
* UK South
    * Offers:
        * AI Enrichment
        * Agentic Retrieval
        * Semantic ranker
        * Availability zones
        * Serverless
        * Query rewrite
* Germany West Central:
    * Offers:
        * AI Enrichment
        * Agentic Retrieval
        * Semantic ranker
        * Availability zones
        * Query rewrite

## How to manage Azure AI Search deployments in high-demand regions
* Consider alternative regions and off-peak deployment
1. Deploy to an alternative region. (Recommended path) Azure AI Search is available across many Azure regions with consistent APIs, SDKs, SLAs, and compliance certifications. For most workloads, the operational difference between regions within the same geography is negligible. See the following section, Criteria for selecting an alternative region, for a full evaluation framework.
2. Retrying the service during off-peak hours is also a viable consideration.
    * Can't do this because can't just wait for another time to do it
* Criteria for selecting an alternative region
    * Network latency
    * Compliance
    * Availability Zones
    * Feature and model availability
    * Data residency and sovereignty
    * Pricing

## Reliability in Azure AI Search
* Production deployment recommendations for reliability
    * Use a billable tier that has at least two replicas. This configuration makes your search service more resilient to transient faults and maintenance operations. It also meets the service-level agreement (SLA) for AI Search. The SLA requires two replicas for read-only workloads and three or more replicas for read-write workloads.
* Reliability architecture overview
    * When you use AI Search, you create a search service. Each search service supports many search indexes that store your searchable content.
    * AI Search isn't designed as a primary data store. Instead, you use indexers to connect your search service to external data sources. An indexer crawls the source data, invokes skills that perform processing and enrichment, and populates your index with the skill outputs.
    * You also configure the number of replicas for your service. In AI Search, a replica is a copy of your service's search engine. You can think of a replica as representing a single virtual machine (VM). Each search service can have between 1 and 12 replicas.
* Resilience to transient faults
    * AI Search indexers have built-in transient fault handling. If a data source is briefly unavailable, the indexer is designed to recover and retry. It uses change tracking to resume indexing from the last successfully indexed document.
* Resilience to availability zone failures
    * Availability zones are physically separate groups of datacenters within an Azure region. When one zone fails, services can fail over to one of the remaining zones
* Behavior when all zones are healthy
    * This section describes what to expect when search services are configured for zone redundancy and all availability zones are operational.
    * Traffic routing between zones: AI Search performs automatic load balancing of all queries and writes across all of the available replicas. 
    * Data replication between zones: Changes in data are automatically replicated between replicas across availability zones.
* Behavior during a zone failure
    * This section describes what to expect when search services are configured for zone redundancy and an availability zone outage occurs.
    * Detection and response: AI Search is responsible for detecting a failure in an availability zone. 
    * Traffic rerouting: When a zone fails, AI Search detects the failure and routes requests to active replicas in the surviving zones.

## Multi-region deployments in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-multi-region?tabs=push-apis%2Capplication-gateway
* This article describes the components of a multi-region solution, which relies on your custom script or code to handle failover if a service becomes unavailable.
* Why use multiple regions?
    * Resiliency to region outages. If there's an outage, Azure AI Search doesn't provide instant failover to another region.
    * Fast performance for a globally distributed application. If indexing and query requests come from around the world, users who are closest to the host data center experience faster performance. Creating more services in regions with close proximity to these users can equalize performance for everyone.
* Data synchronization
    * To synchronize two or more distinct search services, you can either:
        * Push content into an index using Documents - Index (REST API) or an equivalent API in the Azure SDKs.
        * Pull content into an index using an indexer.
    * Push APIs
        * If you use the REST APIs to push content into your index, you can synchronize multiple search services by sending updates to each service whenever changes occur. Ensure that your code handles cases in which an update fails for one service but succeeds for other services.
    * Pull APIs (indexers)
        * If you have an indexer on one search service, you can create a second indexer on a second service to reference the same data source. Each service in each region has its own indexer and target index. Although the indexes are independent and store their own copies of the data, they remain synchronized because the indexers pull from the same source.
* Request failover and redirection
    * For redundancy at the request level, Azure provides several load-balancing options:
        * Azure Application Gateway
            * Use Azure Application Gateway to load balance between servers in a region at the application layer.
            * By default, service endpoints are accessed through a public internet connection. Use Application Gateway if you set up a private endpoint for client connections that originate from within a virtual network.
        * Traffic Manager doesn't provide an endpoint for a direct connection to Azure AI Search. Instead, requests are assumed to flow from Traffic Manager to a search-enabled web client to a search service on the backend. In this scenario, the service and client are in the same region. If one service goes down, the client fails, and Traffic Manager redirects to the remaining client.

## Design patterns for multitenant SaaS applications and Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-modeling-multitenant-saas-applications
* A multitenant application is one that provides the same services and capabilities to any number of tenants who can't see or share the data of any other tenant. This article discusses tenant isolation strategies for multitenant applications built with Azure AI Search.
* Azure AI Search concepts
    * **As a search-as-a-service solution, Azure AI Search allows developers to add rich search experiences to applications without managing any infrastructure or becoming an expert in information retrieval. Data is uploaded to the service and then stored in the cloud. Using simple requests to the Azure AI Search API, the data can then be modified and searched.**
* Search services, indexes, fields, and documents
    * When using Azure AI Search, one subscribes to a search service. 
    * As data is uploaded to Azure AI Search, it's stored in an index within the search service.
    * There can be a number of indexes within a single service. 
    * To use the familiar concepts of databases, the search service can be likened to a database while the indexes within a service can be likened to tables within a database.
    * Each index within a search service has its own schema, which is defined by a number of customizable fields. 
    * Data is added to an Azure AI Search index in the form of individual documents. 
    * Each document must be uploaded to a particular index and must fit that index's schema. 
    * When searching data using Azure AI Search, the full-text search queries are issued against a particular index. 
    * To compare these concepts to those of a database, fields can be likened to columns in a table and documents can be likened to rows.
* Scalability
    * Any Azure AI Search service in the Standard pricing tier can scale in two dimensions: storage and availability.
        * Partitions can be added to increase the storage of a search service.
        * Replicas can be added to a service to increase the throughput of requests that a search service can handle.
* Modeling multitenancy with Azure AI Search
    * Model 2: One service per tenant
        * Maximum level of isolation for its tenants
        * Each service has dedicated storage and throughput for handling search requests
        * Each tenant has individual ownership of API keys.
        * For applications where each tenant has a large footprint or the workload has little variability from tenant to tenant, the service-per-tenant model is an effective choice as resources aren't shared across various tenants’ workloads.
        * The service-per-tenant model is an efficient choice for applications with a global footprint. With geographically distributed tenants, it's easy to have each tenant's service in the appropriate region.

## Manage your Azure AI Search service using REST APIs
* https://learn.microsoft.com/en-us/azure/search/search-manage-rest
* This article discusses:
    * Create or update a service
    * Create a service with an auto-generated DNS label
    * Upgrade a service
    * Change pricing tiers
    * Configure role-based access control for data plane
    * Configure confidential computing
    * Enable Azure role-based access control for data plane
    * Enforce a customer-managed key policy
    * Disable workloads that push data to external resources
    * Create a query key
    * Regenerate an admin key
    * List private endpoint connections
    * List search operations
    * Delete a search service

## Upgrade your Azure AI Search service in the Azure portal
* https://learn.microsoft.com/en-us/azure/search/search-how-to-upgrade
* An upgrade brings older search services to the capabilities of new services created in the same region. Specifically, it upgrades the computing power of the underlying service. This one-time operation doesn't introduce breaking changes to your application, and you shouldn't need to change any code.