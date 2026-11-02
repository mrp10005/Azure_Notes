## Retrieval-Augmented Generation (RAG) evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators

* **Process evaluation assesses the quality of the document retrieval step in RAG systems.**

### Retrieval
* Process evaluation
* Use When: You want to assess textual quality of retrieved context, but you don't have ground truths
* Purpose: Measures how relevant the retrieved context chunks are to addressing a query using an LLM judge
* Output: Binary: Pass/Fail based on threshold (1-5 scale)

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
* To optimize your RAG in a scenario called parameter sweep, you can use these metrics to calibrate the search parameters for the optimal RAG results. Generate different retrieval results for various search parameters such as search algorithms (vector, semantic), top_k, and chunk sizes you're interested in testing.

#### Document retrieval example
```python
testing_criteria = [
    {
        "type": "azure_ai_evaluator",
        "name": "document_retrieval",
        "evaluator_name": "builtin.document_retrieval",
        "initialization_parameters": {
            "ground_truth_label_min": 1,  # SDK default: 0
            "ground_truth_label_max": 5,  # SDK default: 4
        },
        "data_mapping": {
            "retrieval_ground_truth": "{{item.retrieval_ground_truth}}",
            "retrieved_documents": "{{item.retrieved_documents}}",
        },
    },
]
```

* retrieval_ground_truth: contains human-labeled relevance scores per document:
```python
retrieval_ground_truth = [
    {"document_id": "1", "query_relevance_label": 4},
    {"document_id": "2", "query_relevance_label": 2},
]
```

* retrieved_documents contains scores from your search system:
```python
retrieved_documents = [
    {"document_id": "2", "relevance_score": 45.1},
    {"document_id": "6", "relevance_score": 35.8},
]
```

#### Document retrieval output
* document_retrieval evaluator returns multiple metrics for retrieval quality:
```python
[
    {
        "type": "azure_ai_evaluator",
        "name": "Document Retrieval",
        "metric": "ndcg@3",
        "score": 0.646,
        "label": "pass",
        "passed": true
    },
    {
        "type": "azure_ai_evaluator",
        "name": "Document Retrieval",
        "metric": "fidelity",
        "score": 0.019,
        "label": "fail",
        "passed": false
    },
    # more metrics...
]
```