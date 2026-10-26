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
            * View logs in Log Analytics
                1. Under Monitoring, select Logs. Query hub opens by default. You can try the available queries, or close the hub and open a query window in KQL mode to run queries written in the Kusto Query Language (KQL).

                ![kql](images/kql.png "kql")

                2. In a query window, you can run Kusto queries against your logs.

                ![kusto_query](images/kusto_query.png "kusto_query")

                

                