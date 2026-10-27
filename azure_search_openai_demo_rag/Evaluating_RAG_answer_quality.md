# Retrieval-Augmented Generation (RAG) evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators


# RAGChat: Evaluating RAG answer quality
# i'm at 16:30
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
* Uses a gpt model to do the evaluation
* Use more powerful model is better to evaluate
* Ex: Groundedness
    * Pass in answer and sources
    * Evaluator tries to determine if it was a good answer