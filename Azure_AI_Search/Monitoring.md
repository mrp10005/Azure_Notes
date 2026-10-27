# Monitoring with azure ai search

## **NOTE: This is what Azure Monitor has**
* **ignore the link because it's an observability agent I can say I sometimes uses the Observability agent though**
* https://learn.microsoft.com/en-us/azure/azure-monitor/aiops/observability-agent-overview

![azure_monitor](images/azure_monitor.png "azure_monitor")

## Performance
* https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/monitoring.md#dashboard
* To see the performance data, go to the Application Insights resource in your resource group, click on the "Investigate -> Performance" blade and navigate to any HTTP request to see the timing data. To inspect the performance of chat requests, use the "Drill into Samples" button to see end-to-end traces of all the API calls made for any chat request:

![performance](images/performance.png "performance")

___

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

___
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

___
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

___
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

___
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

___
## Azure AI Search monitoring data reference
* https://learn.microsoft.com/en-us/azure/search/monitor-azure-cognitive-search-data-reference

* This article contains all the monitoring reference information for this service.

### Metrics
* This section lists all the automatically collected platform metrics for this service
* Note: All hte below has Rest APIs
* Indexer Processed Files (bytes): Total bytes of source data processed by indexers from file-based datasource (e.g. Blob, ADLS Gen2, File, SharePoint, OneLake)
* Document processed count: Number of documents processed
* Storage Usage: Storage usage (text + vector) for the search service by index
* Vector Storage usage: Vector storage usage for the search service by index
* Compute units used: Compute units consumed by search service operations and index warm windows, in micro-CU-hours (divide the total by 1,000,000 to get CU-hours). Status filter is deprecated.
* Search Latency: Average search latency for the search service. Search latency indicates how long a query takes to complete
* Search queries per second: Search queries per second for the search service
* Skill execution invocation count: Number of skill executions
* Throttled search queries percentage: Percentage of search queries that were throttled for the search service

### Compute units usage
* This metric measures the compute, memory, and I/O resources consumed by your Azure AI Search service, expressed in milli Compute Units (mCUs).
* Search service level: Aggregated compute consumption across the entire service.
* Index level: Consumption scoped to a specific index, useful for identifying which indexes are driving the most resource usage.

___
## Troubleshoot storage and metric discrepancies in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/troubleshoot-storage-metrics
* This article answers common questions about storage metrics that appear inconsistent across the Azure portal, REST APIs, and Azure SDKs.
* **NOTE: I'm not looking through this**

__
## Analyze performance in Azure AI Search (**IMPORTANT TO GET BASELINE NUMBERS)
* https://learn.microsoft.com/en-us/azure/search/search-performance-analysis

* **NOTE: You run these queries in Azure portal (i believe - see above screenshots to confirm)**

### **Develop baseline numbers**
* **In any large implementation, it's critical to do a performance benchmarking test of your Azure AI Search service before you roll it into production. You should test both the search query load that you expect, but also the expected data ingestion workloads (if possible, run both workloads simultaneously). Having benchmark numbers helps to validate the proper search tier, service configuration, and expected query latency.**

### **Use resource logging**
* The most important diagnostic tool at an administrator's disposal is resource logging. Resource logging is the collection of operational data and metrics about your search service. Resource logging is enabled through Azure Monitor. 

#### Throttling behaviors
* Throttling occurs when the search service is at capacity. Throttling can occur during queries or indexing. From the client side, an API call results in a 503 HTTP response when it has been throttled. During indexing, there's also the possibility of receiving a 207 HTTP response, which indicates that one or more items failed to index. This error is an indicator that the search service is getting close to capacity.
* **You can exampine things by writing a Kusto query**
* Below shows the breakdown of HTTP responses from the search service that has been under load

![kusto_query_1](images/kusto_query_1.png "kusto_query_1")

* Below is a time series query to see times where throttling might occur more frequently

![kusto_query_time_series](images/kusto_query_time_series.png "kusto_query_time_series")

#### Query rates
* One potential reason for your search service to throttle requests is due to the sheer number of queries being performed where volume is captured as queries per second (QPS) or queries per minute (QPM). 

![kusto_query_query_rates](images/kusto_query_query_rates.png "kusto_query_query_rates")

#### Impact of indexing on queries
* An important factor to consider when looking at performance is that indexing uses the same resources as search queries. If you're indexing a large amount of content, you can expect to see latency grow as the service tries to accommodate both workloads.

#### Hypothetical Problem: Average query latency was up, average queries per minute didn't have any spikes but shows some variance, and indexing operations ticket up at the same time as the query latency.
* From this insight, we can see that it took about 3 minutes for the search service to become busy enough for indexing to affect query latency. We can also see that after indexing completed, it took another 3 minutes for the search service to complete all the work from the newly indexed content, and for query latency to resolve.

___
## Tips for better performance in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-performance-tips

### Index Size and Schema
#### Be selective in field attribution
* Only select needed fields
* Degradation of indexing performance due to the extra work required to process the content in the field, and then store it within the search inverted index (set the "searchable" attribute only on fields that contain searchable content).
* Creates a larger surface that each query has to cover. All fields marked as searchable are scanned in a full text search.
* Increases operational costs due to extra storage. Filtering and sorting requires additional space for storing original (non-analyzed) strings. Avoid setting filterable or sortable on fields that don't need it.
#### **Query design**
* Number of searchable fields. Each additional searchable field results in more work for the search service
* Use keyword searches, not prefix search or fuzzy search or regex search
* Number of facets. Adding facets to queries requires aggregations for each query. Requesting a higher "count" for a facet also requires extra work by the service.
* Limit high cardinality fields. A high cardinality field refers to a facetable or filterable field that has a significant number of unique values, and as a result, consumes significant resources when computing results. For example, setting a Product ID or Description field as facetable and filterable would count as high cardinality because most of the values from document to document are unique.
* Add partitions for slow individual queries: A partition splits data across extra computing resources. Two partitions split data in half, a third partition splits it into thirds, and so forth.

___

