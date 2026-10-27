# Retrieval-Augmented Generation (RAG) evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators


# RAGChat: Evaluating RAG answer quality
* https://www.youtube.com/watch?v=lyCLu53fb3g

### What affects the quality?
#### Search Step
1. Search engine (ie. Azure AI Search)
2. Search query cleaning
3. search options (hybrid, vector, reranker)
4. Additional search options
5. Data chunk size and overlap
6. Number of results returned
7. Embedding model
#### LLM
1. System prompt
2. Language
3. Message history
4. Model (i.e. GPT 3.5)
5. Temperature
6. Max tokens

### To evaluate
* Keep the seed constant and change other settings

### Automated Evaluation
* Azure-ai-evaluation (python)
* RAGAS
* DeepEval

#### Evaluate with Azure-Ai-Evaluation SDK
* https://github.com/Azure-Samples/rag-with-azure-ai-search-notebooks/blob/main/rag_eval.ipynb
* **NOTE: The code she showed is rag_eval.ipynb**
##### LLM as a Judge Examples
* Uses a gpt model to do the evaluation
* Use more powerful model is better to evaluate
* Ex: Groundedness
    * Pass in answer and sources
    * Evaluator tries to determine if it was a good answer
* How it's done: LLM at a Judge (rag_eval.ipynb)
    1. Connect to openAI
    2. Connect to Azure Search
    3. uery query to search index --> we get sources
    4. We ask LLM to answer based off sources
    5. We get a response with citations
    * Now we have user Query, response and sources (chunks)
    * Now we can evaluate. She said these are the best.
        * Relevance: Inputs: query, response, context
        * Groundedness: Inputs: response and context. Says wether the response was grounded in the context
    * Scores b/n 1 and 5 and reason (from LLM). 5 is best
* SimilarityEvaluator: Looks at ground truth and response. Instead use f1-score
* CoherenceEvaluator and FluencyEvaluator: She said she doesn't use these becuase they're alsmost always 5

##### Bulk Evaluation
* Can say once a week run code from the python sdk
* If you specify an AI project you get the results in Foundry

![bulk_evaluator](../images/bulk_evaluator.png "bulk_evaluator")

___
## RAG Chat app Evaluation Flow
* https://github.com/Azure-Samples/ai-rag-chat-evaluator
#### Cost
1. Generating Ground Truth Data: This is a one-time cost for generating the initial set of questions and answers, and involves pulling data down from your search index and sending it to the GPT model.
2. Running evaluations: Each time you run an evaluation, you may choose to use the GPT-based evaluators (groundedness, coherence, etc) and tokens aren't free