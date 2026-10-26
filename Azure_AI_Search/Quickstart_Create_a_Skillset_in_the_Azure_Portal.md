## Quickstart: Create a skillset in the Azure portal
* https://learn.microsoft.com/en-us/azure/search/search-get-started-skillset
* In this quickstart, you learn how a skillset in Azure AI Search adds optical character recognition (OCR), image analysis, language detection, text merging, and entity recognition to generate text-searchable content in an index.
* You can run the Import data wizard in the Azure portal to apply skills that create and transform textual content during indexing.
* The input is your raw data, usually blobs in Azure Storage.
* The output is a searchable index containing AI-generated image text, captions, and entities.
* You can then query generated content in the Azure portal using Search explorer.
1. First starts by importing data to blob storage with the keyword search scenaria
2. Create a data source
    * Azure AI Search requires a connection to a data source for content ingestion and indexing. In this case, the data source is your Azure Storage account.
    * Select the container you created in your blob storage
3. Add cognitive skills
* The next step is to configure AI enrichment to invoke OCR, image analysis, and entity recognition.
* OCR and image analysis are available for blobs in Azure Blob Storage
* You can also extract entities from text:
    * persons, locations, organization, quantities, person types, phone numbers, dates and times, emails, products, ip addresses, skills, named entities, URLs, events, addresses
* You can also extract visual eatures based on image content:
    * generate tags, categorize content, detect object, detect brands, detect faces, detect improper content
4. Configure the index
    * An index contains your searchable content
    * Default field attributes are based on the skills you selected. For example, fields created by the Entity Recognition skill (persons, locations, and organizations) are Retrievable, Filterable, Facetable, and Searchable. To view and change these attributes, select a field, and then select Configure field.
5. semantic ranking
* https://learn.microsoft.com/en-us/azure/search/search-get-started-semantic?pivots=rest
    * Quickstart: Semantic ranking
6. index scheduling
* Not doing because not scheduled