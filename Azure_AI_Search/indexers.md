## Indexers in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-indexer-overview
* Can use Azure portal, REST API and Azure SDKs
* Indexer in Azure AI Search is a **crawler** that extracts textual data from cloud data sources and **populates a search index** using **field-to-field** mappings **between source data and a search index**. 
* **This approach is sometimes referred to as a 'pull model' because the search service pulls data in without you having to write any code that adds data to an index.**
* Indexers also drive skillset execution and AI enrichment, where you can configure skills to integrate extra processing of content en route to an index. A few examples are OCR over image files, text split skill for data chunking, and calling embedding models to generate vectors for vector search.
* Indexers target supported data sources. An indexer configuration specifies a data source (origin) and a search index (destination). Several sources, such as Azure Blob Storage, have more indexer configuration properties specific to that content type.
* You can run indexers on demand
#### Supported data source having content that you want to chunk
* Azure Blob Storage and Azure Cosmso DB are listed
#### Stages of Indexing
* On an initial run, when the index is empty, an indexer will read in all of the data provided in the table or container. On subsequent runs, the indexer can usually detect and retrieve just the data that has changed. **For blob data, change detection is automatic.**
1. Document Cracking: 
    * Opening files and extracting content
    * **You can also enable image extraction during document cracking for an extra fee.**
    * When the document is a file with embedded images, such as a PDF, the indexer extracts text, images, and metadata. Indexers can open files from Azure Blob Storage,
2. Field Mappings: 
    * **Field mappings associate the content of source field to a destination field in a search index.**
    * An indexer extracts text from a source field and sends it to a destination field in an index or knowledge store. Field mapping occurs after document cracking, but before transformations, when the indexer is reading from the source documents. When you define a field mapping, the value of the source field is sent as-is to the destination field with no modifications. Associate the content of source field to a destination field in a search index
3. Skillset Execution: 
    * **where enrichment occurs**. **Pipeline within a pipeline.** Skillsets can also add natural language processing. For example, you can add text translation or key phrase extraction.
4. Output field mappings: 
    * If you include a skillset, you'll need to specify output field mappings in the indexer definition.
    * Output field mappings allow you to select which parts of this tree to map into fields in your index.
    * **Output field mappings associate the content of an internal enriched document (skill outputs) to destination fields in the index. Unlike field mappings, which are considered optional, an output field mapping is required for any transformed content that should be in the index.**
![indexer_1](images/indexer_1.png "indexer_1")

5. Push into Index

#### **Basic Workflow**
1. Create a data source: Ex: Blob
2. Create an index:
    * As a prerequisite, you must have a predefined index that contains corresponding target fields for any source fields in your external data source. Fields need to match by name and data type.
3. Create and run (or schedule) the indexer
    * An indexer definition consists of properties that uniquely identify the indexer, specify which data source and index to use, and provide other configuration options that influence run time behaviors, including whether the indexer runs on demand or on a schedule.

* You can monitor indexer status in the Azure portal or through Get Indexer Status API. You should also run queries on the index to verify the result is what you expected.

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

## Create an indexer in Azure AI Search
* https://learn.microsoft.com/en-us/azure/search/search-how-to-create-indexers?tabs=portal
* Can use Azure portal, REST API and Azure SDKs
* This article explains the basic steps for creating an indexer that automates data ingestion for supported data sources.
* Raw content indexing (plain text or vectors): Extracts strings and metadata from textual content for full-text search scenarios. It also extracts raw vector content for vector search (for example, vectors in an Azure SQL database or Azure Cosmos DB collection).
* Skills-based indexing: Extends indexing through built-in or custom skills that generate new searchable content. 
#### Indexer patterns
##### Indexer example for content-based indexing
* Required:
    * name: uniquely identifies the indexer in the indexer collection
    * dataSourceName: property that points to a data source object. It specifies a connection to external data
    * targetIndexName: property that points to the destination search index
    * If the source is Blob Storage, you can set a parameter to filter by file extension, see below
```python
{
  "name": (required) String that uniquely identifies the indexer,
  "description": (optional),
  "dataSourceName": (required) String indicating which existing data source to use,
  "targetIndexName": (required) String indicating which existing index to use,
  "parameters": {
    "batchSize": null,
    "maxFailedItems": 0,
    "maxFailedItemsPerBatch": 0,
    "base64EncodeKeys": false,
    "configuration": { "configuration" : { "indexedFileNameExtensions" : ".pdf,.docx" } }
  },
  "fieldMappings": (optional) unless field discrepancies need resolution,
  "disabled": null,
  "schedule": null,
  "encryptionKey": null
}
```

* Field mappings are used to explicitly map source-to-destination fields if there are discrepancies by name or type between a field in the data source and a field in the search index.

##### Indexer example for skills-based indexing
* Skills-based indexing uses AI enrichment to process content that isn't searchable in its raw form. 
```python
{
  "name": (required) String that uniquely identifies the indexer,
  "dataSourceName": (required) String, provides raw content that will be enriched,
  "targetIndexName": (required) String, name of an existing index,
  "skillsetName" : (required for AI enrichment) String, name of an existing skillset,
  "cache":  {
    "storageConnectionString" : (required if you enable the cache) Connection string to a blob container,
    "enableReprocessing": true
    },
  "parameters": { },
  "fieldMappings": (optional) Maps fields in the underlying data source to fields in an index,
  "outputFieldMappings" : (required) Maps skill outputs to fields in an index,
}
```

#### Prepare external data
* Indexers work with datasets. When you run an indexer, it connects to your data source, retrieves data from the container or folder, optionally serializes it into JSON, and then passes it to the search engine for indexing. 

#### Prepare a data source
* Indexers require a data source that specifies the type, container, and connection.

#### Prepare an index
* Indexers also require a search index. Recall that indexers pass data to the search engine for indexing. Just as indexers have properties that determine execution behavior, an index schema has properties that profoundly affect how strings are indexed (only string fields are analyzed and tokenized).
1. Start with Create a search index.
2. Set up the fields collection and field attributes.
    * Fields are the only targets for incoming content
    * Indexers can automatically map source fields to target index fields when the names and types are equivalent. 
3. Review the analyzer assignments on each field. Analyzers can transform strings. As such, indexed strings might be different from what you passed in

* During indexing, an indexer only checks field names and types. There's no validation step that ensures incoming content is correct for the corresponding search field in the index.

#### Create an indexer
* When you're ready to create an indexer on a remote search service, you need a search client. A search client can be the Azure portal, a REST client, or application code that instantiates an indexer client.

![azure_portal_create_indexer](images/azure_portal_create_indexer.png "azure_portal_create_indexer")

#### Run the indexer
* Indexer execution is the moment of truth where you find out whether there are problems with connections, field mappings, or skillset construction.

#### Change detection and internal state
* If your data source supports change detection, an indexer can detect underlying changes in the data and process just the new or updated documents on each indexer run, leaving unchanged content as-is. 
* Azure Storage has built-in change detection, which means an indexer can recognize new and updated documents automatically. Blob Storage datetime stamps so the indexer uses this info to determine which documents to update in the index
* Indexers keep track of the last document they processed from the data source through an internal high water mark.

## Run or reset indexers, skills, or documents
* https://learn.microsoft.com/en-us/azure/search/search-howto-run-reset-indexers?tabs=portal
* Can use Azure portal, REST API and Azure SDKs
* Run several ways:
    * Immediately upon indexer creation
    * Run on a schedule
    * Run on demand, with or without a reset
#### How indexers connect to Azure resources
* Depending on the external data source, you can use keys or roles to authenticate the connection.
#### Indexer execution
* A search service runs one indexer job per search unit. Every search service starts with one search unit, but each new partition or replica increases the search units of your service
* Number of search units determines how many indexers can run at once
* Once indexer execution starts, you can't pause or stop it.
#### Indexer execution environment
* (default) A multitenant environment has content processors that Microsoft manages and secures at no extra cost. 
#### Run without reset
* Incremental indexing starts by locating an internal high-water mark to find the last updated search document. This document becomes the starting point for indexer execution
#### Reset indexers
* To rebuild all or part of an index, use Reset APIs
* After reset, follow with a Run command to reprocess new and existing documents
#### How to reset and run indexers
* Reset clears the high-water mark. All documents in the search index are flagged for full overwrite, without inline updates or merging into existing content. For indexers with a skillset and enrichment caching (preview), resetting the index also implicitly resets the skillset.
* Can't undo reset

![reset_indexer](images/reset_indexer.png "reset_indexer")

## Field mappings and transformations using Azure AI Search indexers
* https://learn.microsoft.com/en-us/azure/search/search-indexer-field-mappings?tabs=rest
* Azure AI Search is available through the Azure portal, REST APIs, and Azure SDKs. 
* This article explains how to set explicit field mappings that establish the data path between source fields in a supported data source and target fields in a search index.

![indexer_pipeline](images/indexer_pipeline.png "indexer_pipeline")

#### When to set a field mapping
* When an Azure AI Search indexer loads a search index, it determines the data path using source-to-destination field mappings. 
* Implicit field mappings are internal and occur when field names and data types are compatible between the source and destination. 
* **If inputs and outputs don't match, you can define explicit field mappings to set up the data path, as described in this article.**
* Field mappings apply to:
    * Physical data structures on both sides of the data path. Logical data structures created by skills reside only in memory. Use outputFieldMappings to map in-memory nodes to output fields in a search index.
    * Top-level search fields only, where the targetFieldName is either a simple field or a collection. A target field can't be a complex type.
#### Supported scenarios
* Use-Case: Name discrepancy: If your indexing requirements include retrieving content from multiple data sources, where field names vary among the sources, you could use a field mapping to clarify the path.
* Use-Case: Type discrepancy: Suppose you want a source integer field to be of type Edm.String so that it's searchable in the search index. Because the types are different, you need to define a field mapping in order for the data path to succeed.
    * Ex: Making sure patents are strings, not integers
* If no field mappings are present, indexers assume data source fields should be mapped to index fields with the same name. Adding a field mapping overrides the default field mappings for the source and target field.
* Complex fields aren't supported in a field mapping. Your source structure (nested or hierarchical structures) must exactly match the complex type in the index so that the default mappings work. If you get an error similar to *"Field mapping specifies target field 'Address/city' that doesn't exist in the index",* it's because target field mappings can't be a complex type.
#### **Define a field mapping**
* Example is using REST APIs
1. Use Create Indexer or Create or Update Indexer or an equivalent method in an Azure SDK. Here's an example of an indexer definition.
2. Fill out the fieldMappings array to specify the mappings. A field mapping consists of three parts
    1. sourceFieldName: Field in your data source
    2. targedFieldName: Field in your search index
    3. mappingFunction: optional. Consists of predefined functions that transform data
```python
{
   "name": "myindexer",
   "description": null,
   "dataSourceName": "mydatasource",
   "targetIndexName": "myindex",
   "schedule": { },
   "parameters": { },
   "fieldMappings": [
      {
    "sourceFieldName": "_city",
    "targetFieldName": "city",
    "mappingFunction": null
  }
   ],
   "disabled": false,
   "encryptionKey": { }
 }
```

#### Example: Name or type discrepancy
* An explicit field mapping establishes a data path for cases where name and type aren't identical.
```python
PUT https://[service name].search.windows.net/indexers/myindexer?api-version=[api-version]
Content-Type: application/json
api-key: [admin key]
{
    "dataSourceName" : "mydatasource",
    "targetIndexName" : "myindex",
    "fieldMappings" : [ { "sourceFieldName" : "_city", "targetFieldName" : "city" } ]
}
```

#### extractTokenAtPosition function
* Splits a string field using the specified delimiter, and picks the token at the specified position in the resulting split.
* parameters
    * delimiter: a string to use as the separator when splitting the input string.
    * position: an integer zero-based position of the token to pick after the input string is split.
* For example, if the input is Jane Doe, the delimiter is " "(space) and the position is 0, the result is Jane; if the position is 1, the result is Doe. If the position refers to a token that doesn't exist, an error is returned.

##### Example - extract a name (**GOOD EXAMPLE**)
* Your data source contains a PersonName field, and you want to index it as two separate FirstName and LastName fields. You can use this function to split the input using the space character as the delimiter.

```python
"fieldMappings" : [
  {
    "sourceFieldName" : "PersonName",
    "targetFieldName" : "FirstName",
    "mappingFunction" : { "name" : "extractTokenAtPosition", "parameters" : { "delimiter" : " ", "position" : 0 } }
  },
  {
    "sourceFieldName" : "PersonName",
    "targetFieldName" : "LastName",
    "mappingFunction" : { "name" : "extractTokenAtPosition", "parameters" : { "delimiter" : " ", "position" : 1 } }
  }]
  ```

  #### Example - decode blob metadata
  * Some Azure storage clients automatically URL-encode blob metadata if it contains non-ASCII characters. However, if you want to make such metadata searchable (as plain text), you can use the urlDecode function to turn the encoded data back into regular strings when populating your search index.
```python
"fieldMappings" : [
  {
    "sourceFieldName" : "UrlEncodedMetadata",
    "targetFieldName" : "SearchableMetadata",
    "mappingFunction" : {
      "name" : "urlDecode"
    }
  }
]
```

## Search over Azure Blob Storage Content
* https://learn.microsoft.com/en-us/azure/search/search-blob-storage-integration
* Azure AI Search is available through the Azure portal, REST APIs, and Azure SDKs.
* In this article, review the basic workflow for extracting content and metadata from blobs and sending it to a search index in Azure AI Search. The resulting index can be queried using full text search or vector search.

#### What is means to add search over blob data
* **NOTE: This is part of the indexer feature, that's why I wrote it here and that's why the article has it listed in the directory it's in**
* Inputs are your blobs, in a single container, in Azure Blob Storage. Blobs can be almost any kind of text data. 
* Output is always an Azure AI Search index, used for fast text search, retrieval, and exploration in client applications.
* Azure AI Search integrates with Azure Blob Storage at the indexing layer, importing your blob content as search documents that are indexed into inverted indexes and other query structures that support free-form text queries, vector queries, and filter expressions.

#### Resources used in a blob-search solution
* You need Azure AI Search, Azure Blob Storage, and a client. Azure AI Search is typically one of several components in a solution, where your application code issues query API requests and handles the response. You might also write application code to handle indexing
* Image below shows in your Storage Account portal page how to set up Azure AI Search on your blob storage

![azure_data_management_blob_storage_ai_search](images/azure_data_management_blob_storage_ai_search.png "azure_data_management_blob_storage_ai_search")

#### How blobs are indexed
* By default, most blobs are indexed as a single search document in the index
* Textual content of a document is extracted into a string field named "content". You can also extract standard and user-defined metadata.

#### Use a blob indexer for content extraction (**IMPORTANT**)
* Blobs in Azure Storage are indexed using the blob indexer. You can invoke this indexer by using the Azure AI Search command w/ a REST API
* In code, you use this indexer by setting the type, and by providing connection information that includes an Azure Storage account along with a blob container. You can subset your blobs by creating a virtual directory, which you can then pass as a parameter, or by filtering on a file type extension.
* An indexer "cracks a document", opening a blob to inspect content. After connecting to the data source, it's the first step in the pipeline. For blob data, this is where PDF, Office docs, and other content types are detected. Document cracking with text extraction is no charge. 
* PDFs are a supported type as with zip, emails, doc/docx

## Index data from Azure Blob Storage
* https://learn.microsoft.com/en-us/azure/search/search-how-to-index-azure-blob-storage
* Azure AI Search is available through the Azure portal, REST APIs, and Azure SDKs.
* The blob indexer imports content from Azure Blob Storage and makes it searchable in Azure AI Search. The indexer receives blobs in a single container as input. The output is a search index that stores searchable content and metadata in individual fields.

#### Supported tasks
* Data indexing and incremental indexing: It detects new and updated files and metadata through built-in change detection
* Deletion detection: The indexer can detect deletions through native soft delete or through custom metadata.
* Applied AI through skillsets: The indexer fully supports skillsets. This support includes key features like integrated vectorization, which adds data chunking and embedding.

#### 1. Determine which blobs to index
* An indexer typically creates one search document per blob, where the text content and metadata are captured as searchable fields in an index

##### 1.b. Indexing blob metadata
* You can index blob metadata alongside content. The indexer extracts metadata properties and stores them in index fields, which is useful for creating filters and queries.
* The indexer populates only metadata fields that are already defined in your search index.
* If a field isn't defined, the metadata value is extracted during indexing but silently discarded

##### 1.c. Standard blob metadata properties (**IMPORTANT TO MAKING SURE MATTERS ARE FOR SPECIFIC USERS ONLY)
* For standard blob metadata, define fields in your index using the same underscored names
* metadata_storage_name (Edm.String) is the file name of the blob. For example, if you have a blob /my-container/my-folder/subfolder/resume.pdf, the value of this field is resume.pdf.
* metadata_storage_last_modified (Edm.DateTimeOffset) is the last modified timestamp for the blob. Azure AI Search uses this timestamp to identify changed blobs and avoid reindexing everything after the initial indexing.

#### 2. Define the data source
1. Create or update a data source to set its definition:
```python
{
    "name" : "my-blob-datasource",
    "type" : "azureblob",
    "credentials" : { "connectionString" : "DefaultEndpointsProtocol=https;AccountName=<account name>;AccountKey=<account key>;" },
    "container" : { "name" : "my-container", "query" : "<optional-virtual-directory-name>" }
}
```
##### 2.a. Add search fields to an index
* In a search index, add fields to accept the content and metadata of your Azure blobs.
1. Create or update an index to define search fields that store blob content and metadata:
```python
POST https://[service name].search.windows.net/indexes?api-version=2026-04-01
{
    "name" : "my-search-index",
    "fields": [
        { "name": "ID", "type": "Edm.String", "key": true, "searchable": false },
        { "name": "content", "type": "Edm.String", "searchable": true, "filterable": false },
        { "name": "metadata_storage_name", "type": "Edm.String", "searchable": false, "filterable": true, "sortable": true  },
        { "name": "metadata_storage_size", "type": "Edm.Int64", "searchable": false, "filterable": true, "sortable": true  },
        { "name": "metadata_storage_content_type", "type": "Edm.String", "searchable": false, "filterable": true, "sortable": true },        
    ]
}
```
2. Add a content field to store extracted text from each file through the blob's content property. You aren't required to use this name, but by using it, you can take advantage of implicit field mappings.
3. Add fields for standard metadata properties. The indexer can read custom metadata properties, standard metadata properties, and content-specific metadata properties.

#### 3. Configure and run the blob indexer
* After you create the index and data source, create the indexer.
* Indexer configuration specifies the inputs, parameters, and properties that control runtime behaviors. You can also specify which parts of a blob to index.
1. Create or update an indexer by giving it a name and referencing the data source and target index:
2. Specify field mappings if there are differences in field name or type, or if you need multiple versions of a source field in the search index.
    * In blob indexing, you can often omit field mappings because the indexer has built-in support for mapping the content and metadata properties to similarly named and typed fields in an index. For metadata propert
```python
POST https://[service name].search.windows.net/indexers?api-version=2026-04-01
{
  "name" : "my-blob-indexer",
  "dataSourceName" : "my-blob-datasource",
  "targetIndexName" : "my-search-index",
  "parameters": {
      "batchSize": null,
      "maxFailedItems": null,
      "maxFailedItemsPerBatch": null,
      "configuration": {
          "indexedFileNameExtensions" : ".pdf,.docx",
          "excludedFileNameExtensions" : ".png,.jpeg",
          "dataToExtract": "contentAndMetadata",
          "parsingMode": "default"
      }
  },
  "schedule" : { },
  "fieldMappings" : [ ]
}
```

#### Index data from multiple Azure Blob containers to a single index
* **Remember that an indexer can only index data from a single container.**
* I'm not going to write about this