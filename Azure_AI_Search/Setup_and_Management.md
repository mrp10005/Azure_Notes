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