## Indexers in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-indexer-overview
* Indexer in Azure AI Search is a **crawler** that extracts textual data from cloud data sources and **populates a search index** using **field-to-field** mappings **between source data and a search index**. 
* **This approach is sometimes referred to as a 'pull model' because the search service pulls data in without you having to write any code that adds data to an index.**
* Indexers also drive skillset execution and AI enrichment, where you can configure skills to integrate extra processing of content en route to an index. A few examples are OCR over image files, text split skill for data chunking, and calling embedding models to generate vectors for vector search.
* Indexers target supported data sources. An indexer configuration specifies a data source (origin) and a search index (destination). Several sources, such as Azure Blob Storage, have more indexer configuration properties specific to that content type.
* You can run indexers on demand
#### Supported data source having content that you want to chunk
* Azure Blob Storage and Azure Cosmso DB are listed
#### Stages of Indexing
* On an initial run, when the index is empty, an indexer will read in all of the data provided in the table or container. On subsequent runs, the indexer can usually detect and retrieve just the data that has changed. **For blob data, change detection is automatic.**
1. Document Cracking: Opening files and extracting content
2. Field Mappings: An indexer extracts text from a source field and sends it to a destination field in an index or knowledge store. Field mapping occurs after document cracking, but before transformations, when the indexer is reading from the source documents. When you define a field mapping, the value of the source field is sent as-is to the destination field with no modifications. Associate the content of source field to a destination field in a search index
3. Skillset Execution: Skillsets can also add natural language processing. For example, you can add text translation or key phrase extraction.
4. Output field mappings: Output field mappings associate the content of an internal enriched document (skill outputs) to destination fields in the index. Unlike field mappings, which are considered optional, an output field mapping is required for any transformed content that should be in the index.
* https://learn.microsoft.com/en-us/azure/search/search-get-started-skillset
    * The indexer automates the process of extracting content from your data source, loading the index, and driving skillset execution.
5. Push into Index
#### Indexer scenarios and use cases
        * Tutorial: Index from multiple data sources using the .NET SDK
            * https://learn.microsoft.com/en-us/azure/search/tutorial-multiple-data-sources
                * **This shows how to pull data from blob storage and cosmos db and populate the same indexer with the data. You just need to have the same ID (for me MatterName) for the indexer to merge the two. So for me it's PDFs in Blob Storage the indexer is pulling data from to save the data and embeddings in Azure Cosmos DB**
                * Azure AI Search supports importing, analyzing, and indexing data from multiple data sources into a single consolidated search index.
                * This C# tutorial uses the Azure.Search.Documents client library in the Azure SDK for .NET to index sample hotel data from an Azure Cosmos DB instance. You then merge the data with hotel room details drawn from Azure Blob Storage documents. The result is a combined hotel search index containing hotel documents, with rooms as complex data types.
                * This tutorial uses Azure.Search.Documents to create and run multiple indexers. You upload sample data to two Azure data sources and configure an indexer that pulls from both sources to populate a single search index. The two data sets must have a value in common to support the merge. In this tutorial, that field is an ID. As long as there's a field in common to support the mapping, an indexer can merge data from disparate resources: structured data from Azure SQL, unstructured data from Blob Storage, or any combination of supported data sources on Azure.
                * **COSMOS DB**
                    * **THIS IS IMPORTANT**
                    * NOTE: Here they're manually loading data
                    1. Go to your Azure Cosmos DB account in the Azure portal
                    2. From the left pane, select Data Explorer.
                    3. Select New Container > New Database.
                    4. Enter matter-db for the name. Accept the default values for the remaining settings.
                    5. Create a container that targets the database you previously created. Enter mattters for the container name and /MatterName for the partition key.
                * Azure blob storage
                    1. Go to your Azure Storage account in the Azure portal
                    2. From the left pane, select Data storage > Containers.
                    3. Create a blob container named hotel-rooms to store the sample hotel room JSON files. You can set the access level to any valid value.
                    4. They then manually uploaded json files
                    5. Make a note of the account name and a connection string. You need both values for appsettings.json in a later step.
                * Azure AI Search
                    * Copy an admin key and URL for Azure AI Search
                * Map key fields
                    * Merging content requires that both data streams are targeting the same documents in the search index.
                    * In Azure AI Search, the key field uniquely identifies each document. Every search index must have exactly one key field. 
                * The code, which I'm not going to show because it's in C#
                    * Creates a new data source and an indexer that maps Azure Cosmos DB data to index fields. These are both objects in Azure AI Search.
                    * Runs the indexer to load hotel data from Azure Cosmos DB.
                    * Creates a second data source and an indexer that maps JSON blob data to index fields.
                    * Runs the second indexer to load hotel room data from Blob Storage.
                * Create an Index
                    * This sample program uses CreateIndexAsync to define and create an Azure AI Search index
                * Create Azure Cosmos DB data source and indexer
                    * After the Azure Cosmos DB indexer runs, the search index contains a full set of sample hotel documents. 
                * Create Blob Storage data source and indexer
                    * After the data source is created, the program sets up a blob indexer named hotel-rooms-blob-indexer, as shown below.
                * Search
                    * After you run the program, you can explore the populated search index using Search explorer in the Azure portal.