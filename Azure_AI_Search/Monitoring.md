# Monitoring with azure ai search

### NOTE: Configure diagnostic logging for Azure AI Search is also in Setup_and_Management.md

## Configure diagnostic logging for Azure AI Search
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

## Diagnostic Settings in Azure Monitor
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

## Monitor Azure AI Search (Monitor Data)
* https://learn.microsoft.com/en-us/azure/search/monitor-azure-cognitive-search
#### Article discusses:
* The types of monitoring data you can collect for this service.
* Ways to analyze that data.
* The Azure Monitor service collects and aggregates metrics and logs from every component of your system. Azure Monitor provides you with a view of availability, performance, and resilience, and notifies you of issues. You can use the Azure portal, PowerShell, Azure CLI, REST API, or client libraries to set up and view monitoring data.
* Azure Monitor similarly organizes core monitoring data into metrics and logs based on resource types, also called namespaces.
#### Data Storage
* For Azure Monitor:
    * Metrics data is stored in the Azure Monitor metrics database.
    * Log data is stored in the Azure Monitor logs store. Log Analytics is a tool in the Azure portal that can query this store.
#### Azure Monitor platform metrics
* Metrics
    * Individually defined for each namespace.
    * Stored in the Azure Monitor time-series metrics database.
    * Lightweight and capable of supporting near real-time alerting.
    * Used to track the performance of a resource over time.
* Supported metrics:
    * https://learn.microsoft.com/en-us/azure/azure-monitor/reference/metrics-index
        * I then saw Microsoft.ApiManagement
            * metrics:
                * gateways:
                    * https://learn.microsoft.com/en-us/azure/azure-monitor/reference/supported-metrics/microsoft-apimanagement-gateways-metrics
                        * Category: Utilization:
                            * CUP Utilization: Total processor usage across all cores of the API gateway
                            * memory Utilization: Percentage of physical memory in use by active processes within the API gateway.
                * service: 
                    * https://learn.microsoft.com/en-us/azure/azure-monitor/reference/supported-metrics/microsoft-apimanagement-service-metrics
                        * Category: Capacity
                            * Capacity: Utilization metric for ApiManagement service. Note: For skus other than Premium, 'Max' aggregation will show the value as 0.
                            * CPU Percentage of Gateway: CPU Percentage of Gateway for SKUv2 services
                            * Memory Percentage of Gateway: Memory Percentage of Gateway for SKUv2 services
                        * Category: Gateway Requests
                            * Duration of Backend Requests
                            * Overall Duration of Gateway Requests
                            * Requests
        * Log Categories
            * Service
                * https://learn.microsoft.com/en-us/azure/azure-monitor/reference/supported-logs/microsoft-apimanagement-service-logs
                    * DeveloperPortalAuditLogs: Diagnostic Logs for API Management Developer Portal API.
                    * GatewayLlmLogs: Gateway Logs related to language models for API Management Language.
            * Service/workspaces
                * https://learn.microsoft.com/en-us/azure/azure-monitor/reference/supported-logs/microsoft-apimanagement-service-workspaces-logs
                    * GatewayLogs: Logs from multiple Azure resources
#### Azure Monitor resource logs
* Resource logs provide insight into operations that were done by an Azure resource
#### Azure activity log
* The activity log contains subscription-level events that track operations for each Azure resource as seen from outside that resource; for example, creating a new resource or starting a virtual machine.
#### Analyze monitoring data
##### Azure Monitor Tools
* Metrics explorer, a tool in the Azure portal that allows you to view and analyze metrics for Azure resources.
* Log Analytics, a tool in the Azure portal that allows you to query and analyze log data by using the Kusto query language (KQL). 
* The activity log, which has a user interface in the Azure portal for viewing and basic searches. To do more in-depth analysis, you have to route the data to Azure Monitor logs and run more complex queries in Log Analytics.
#### Alerts
##### Types of alerts
* metric alerts
* log alerts
* activity alerts
##### Azure AI Search alert rules (**this I can talk about**)
* Search Latency (metric alert)
    * Condition: Whenever the average search latency is greater than a user-specified threshold (in seconds)
    * Description: Send an alert when average query response time exceeds the threshold.
* Storage Usage
* Compute Usage

## **Monitor query requests in Azure AI Search (Monitor queries) IMPORTANT**
* https://learn.microsoft.com/en-us/azure/search/search-monitor-queries
### **NOTE: Talk about: The Azure portal shows basic metrics about query latency, query load (QPS), and throttling.**
* This article explains how to measure query performance and volume using built-in metrics and diagnostic logging.
* The Azure portal shows basic metrics about query latency, query load (QPS), and throttling.
#### Query volume (QPS)
* Volume is measured as Search Queries Per Second (QPS), a built-in metric that can be reported as an average, count, minimum, or maximum values of queries that execute within a one-minute window.

![query_volume](images/query_volume.png "query_volume")

#### Query performance
* Available on the Monitoring tab
##### Search latency
* How long a query takes to complete
##### Throttled queries
* Throttled queries refers to queries that are dropped instead of processed

#### Explore metrics in the Azure portal
* Example below:
1. Under the Monitoring section, select Metrics to open the metrics explorer with the scope set to your search service.
2. Under Metric, choose one from the dropdown list and review the list of available aggregations for a preferred type.

![azure_portal_monitorig_metric](images/azure_portal_monitorig_metric.png "azure_portal_monitorig_metric")

#### Return query strings entered by users (good adhoc example but you'd want to build reports)
1. Under the Monitoring section, select Logs to open up an empty query window in Log Analytics.

![azure_portal_return_query_strings](images/azure_portal_return_query_strings.png "azure_portal_return_query_strings")

#### Identify long-running queries
1. Under the Monitoring section, select Logs to query for log information.
2. you can write a query in kusto

![azure_portal_long_queries](images/azure_portal_long_queries.png "azure_portal_long_queries")

#### Create a metric alert
* A metric alert establishes a threshold for sending a notification or triggering a corrective action that you define in advance. You can create alerts related to query execution, but you can also create them for resource health, search service configuration changes, skill execution, and document processing (indexing).
##### How to do it:
1. Under Monitoring, select Alerts and then select Create alert rule.

2. Under Condition, select Add.

3. Configure signal logic. For signal type, choose metrics and then select the signal.

4. After selecting the signal, you can use a chart to visualize historical data for an informed decision on how to proceed with setting up conditions.

5. Next, scroll down to Alert logic. For proof-of-concept, you could specify an artificially low value for testing purposes.

6. Next, specify or create an Action Group. This is the response to invoke when the threshold is met. It might be a push notification or an automated response.

7. Last, specify Alert details. Name and describe the alert, assign a severity value, and specify whether to create the rule in an enabled or disabled state.

## Monitor indexer status and results in Azure AI Search (**IMPORTANT**)
* https://learn.microsoft.com/en-us/azure/search/search-monitor-indexers
* You can monitor indexer processing in the Azure portal, or programmatically through REST calls or an Azure SDK.
* In addition to status about the indexer itself, you can review start and end times, and detailed errors and warnings from a particular run.
### Monitor using Azure portal
* Note: Indexers processing lots of data can restart but then immediately pick up where they left off

![azure_portal_monitor_indexers](images/azure_portal_monitor_indexers.png "azure_portal_monitor_indexers")

* To see detailed logs for a specific run, select the run’s Status value (for example, Failed), and then select "Download as CSV".

* Below image, Indexer summary chart displays a graph of the number of documents processed in its most recent runs.
![azure_portal_monitor_indexers_specific_run](images/azure_portal_monitor_indexers_specific_run.png "azure_portal_monitor_indexers_specific_run")

* Below image, Execution details. Includes start and end times and any errors and warning that occurred

![azure_portal_monitor_indexers_specific_run_execution_details](images/azure_portal_monitor_indexers_specific_run_execution_details.png "azure_portal_monitor_indexers_specific_run_execution_details")

* Document specific problems, they're listed in the Errors and Warning field

![azure_portal_monitor_indexers_specific_run_errors_and_warnings](images/azure_portal_monitor_indexers_specific_run_errors_and_warnings.png "azure_portal_monitor_indexers_specific_run_errors_and_warnings")

### Monitor with Azure Monitoring Metrics
( Azure AI Search is a monitored resource in Azure Monitor, which means that you can use Metrics Explorer to see basic metrics about the number of indexer-processed documents and skill invocations. These metrics can be used to monitor indexer progress and set up alerts.)

* Below shows the number of documents processed by indexers within a service over an hour, split up by indexer name.

![azure_monitoring_metrics_indexers](images/azure_monitoring_metrics_indexers.png "azure_monitoring_metrics_indexers")

* Image below shows number of skill invocations over the same hour interval.

![azure_monitoring_metrics_skill_invocations](images/azure_monitoring_metrics_skill_invocations.png "azure_monitoring_metrics_skill_invocations")

### Azure AI Search monitoring data reference
* https://learn.microsoft.com/en-us/azure/search/monitor-azure-cognitive-search-data-reference

