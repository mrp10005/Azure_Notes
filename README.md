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