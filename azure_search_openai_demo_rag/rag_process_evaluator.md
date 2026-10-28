## Retrieval-Augmented Generation (RAG) evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators

* **Process evaluation assesses the quality of the document retrieval step in RAG systems.**

### Document Retrieval
* Process evaluation
* use when: Retrieval quality is a bottleneck for your RAG, and you have query relevance labels (ground truth) for precise search quality metrics for debugging and parameter optimization
* purpose: Measures search quality metrics (Fidelity, NDCG, XDCG, Max Relevance, Holes) by comparing retrieved documents against ground truth labels
* output: Composite: Fidelity, NDCG, XDCG, Max Relevance, Holes (with Pass/Fail)
    * Fidelity: How well the top n retrieved chunks reflect the content for a given query: number of good documents returned out of the total number of known good documents in a dataset
    * NDCG: How good are the rankings to an ideal order where all relevant items are at the top of the list
    * XDCG: How good the results are in the top-k documents regardless of scoring of other index documents
    * Max Rrelevance N: Maximum relevance in the top-k chunks
    * Holes: Number of documents with missing query relevance judgments, or ground truth

### Retrieval
* Process evaluation
* Use When: You want to assess textual quality of retrieved context, but you don't have ground truths
* Purpose: Measures how relevant the retrieved context chunks are to addressing a query using an LLM judge
* Output: Binary: Pass/Fail based on threshold (1-5 scale)