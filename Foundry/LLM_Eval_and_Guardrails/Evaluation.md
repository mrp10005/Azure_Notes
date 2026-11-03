# Evaluation

## Evaluation in Microsoft Foundry
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-overview
* In Microsoft Foundry, you can evaluate existing outputs in a test dataset, generate responses from a model or agent by using test inputs, or evaluate production traces.
#### Build an evaluation workflow
1. Choose what to evaluate. Select an individual turn or a complete conversation, and use an existing dataset, generated responses, simulated conversations, or production traces.
2. Select evaluators. Choose the quality and safety metrics that matter for your application, such as task completion, relevance, groundedness, similarity, or content safety.
3. Run the evaluation. Run it once during development, add it to CI/CD, or configure recurring evaluation for production.
4. Review and improve. Analyze aggregate metrics and individual results, compare versions, and address recurring failure patterns.

__

## Set up permissions for Microsoft Foundry evaluation workflows
* https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluation-permissions
* Not going to do too much with this and don't need to
* Start with the common evaluation role, and then add roles only if your workflow uses scheduled or continuous evaluation, traces, or your own storage account.
##### Find the roles for your workflow
##### Add permissions for trace-based workflows
##### Add permissions for your own storage account

__

## Rate limits, region support, and enterprise features for evaluation
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-regions-limits-virtual-network
* Not going to do too much with this and don't need to
* This article provides an overview of which regions support AI-assisted evaluators, the rate limits that apply to evaluation runs, how to configure virtual network support for network isolation, and using your own storage account to run evaluations.
##### Supported regions for Agent playground evaluations
##### Supported regions for batch evaluations
##### Supported regions for risk and safety evaluators
##### Supported regions for AI red teaming
* Only East US 2 and North Central US (the others have a lot more)
##### Supported regions for data generation
* The following regions support synthetic data generation and trace-to-dataset generation
#### Rate limits
* Maximum size per row: 2 MB
* Maximum rows per batch evaluation: 100,000

___

## Configure virtual network support for evaluation in Microsoft Foundry
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-virtual-network
* Not going to do much of this because I don't think I need it
* Use a virtual network (VNet) to isolate evaluation traffic in Microsoft Foundry. This article helps you choose the appropriate network setup guidance, configure evaluation-specific requirements, and resolve common network-related evaluation errors.

___

## Summary of Evaluators
| Evaluator Type | Evaluator | Description | Use When | Required inputs | Output |
| --- | --- | --- | --- | --- | --- |
| General purpose | Coherence | Directly addresses the question with clear connections between sentences and paragraphs, using appropriate transitions and a logical sequence of ideas | logical flow and argumentation matter — for example, in question answering or summarization | (query, response) or messages |
| General purpose | Fluency | Focuses on grammatical accuracy, vocabulary range, sentence complexity, coherence, and overall readability | grammatical quality and readability matter independent of content | response or messages |
| Textual Similarity | Similarity | measures the degrees of semantic similarity between the generated text and its ground truth with respect to a query | semantic meaning matters | (query, response, ground_truth) or (messages, ground_truth) | 1-5 integer |
| Textual Similarity | F1 score | Measures the similarity by shared tokens between the generated text and the ground truth. It focuses on both precision and recall | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking. | none | 0-1 float |
| Textual Similarity | BLEU score | measures how closely the generated text matches the reference text. It's well-suited for machine translation quality assessment, where exact n-gram matches between system output and human reference translations are a meaningful proxy for quality | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking | none | 0-1 float |
| Textual Similarity | GLEU score | Measures the similarity by shared n-grams between the generated text and ground truth. | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking | none | 0-1 float |
| Textual Similarity | ROUGE score | Computes the Recall-Oriented Understudy for Gisting Evaluation (ROUGE) scores, a set of metrics used to evaluate automatic summarization and machine translation. It measures the overlap between generated text and reference summaries, with a focus on recall. Returns precision, recall, and F1 | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking | Required: rouge_type; optional: precision_threshold, recall_threshold, f1_score_threshold | F1 score; precision, recall, and per-metric results in properties |
| Textual Similarity | METEOR score | Measures the similarity by shared n-grams between the generated text and the ground truth | when exact token overlap is the criterion, such as machine translation quality assessment, fixed-answer retrieval, or NLP benchmarking | none | 0-1 float |
| RAG - Process | Document Retrieval | How well does retrieval match ground truth labels (requires qrels)? | Retrieval quality is a bottleneck for your RAG, and you have query relevance labels (ground truth) for precise search quality metrics for debugging and parameter optimization | retrieval_ground_truth, retrieved_documents | Composite: Fidelity, NDCG, XDCG, Max Relevance, Holes (with Pass/Fail) |
| RAG - Process | Retrieval | Measures how relevant the retrieved context chunks are to addressing a query using an LLM judge | You want to assess textual quality of retrieved context, but you don't have ground truths | query, context | Binary: Pass/Fail based on threshold (1-5 scale) |
| RAG - System | Groundedness | Checks whether a response is supported by the retrieved context | You want a well-rounded groundedness definition that works with agent inputs, and bring your own GPT models as the LLM-judge | response and context | Binary: Pass/Fail based on threshold (1-5 scale) |
| RAG - System | Relevance | Checks whether a response addresses the question appropriately | You want to assess how well the RAG response addresses the query but don't have ground truths | query, response, context | Binary: Pass/Fail based on threshold (1-5 scale) |

## General purpose evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/general-purpose-evaluators
* General-purpose evaluators assess the writing quality of AI-generated text independent of specific use cases.
#### Coherence and Fluency
#### Example Input
* Your test dataset should contain the fields referenced in your data mappings:
```python
{"query": "What are the benefits of renewable energy?", "response": "Renewable energy reduces carbon emissions, lowers long-term costs, and provides energy independence."}
{"query": "How does photosynthesis work?", "response": "Plants convert sunlight, water, and carbon dioxide into glucose and oxygen through chlorophyll in their leaves."}
{"messages": [{"role": "user", "content": "What are the benefits of renewable energy?"}, {"role": "assistant", "content": "Renewable energy reduces carbon emissions, lowers long-term costs, and provides energy independence."}]}
```
#### Configuration example
* Data mapping syntax:
    * {{item.field_name}} references fields from your test dataset (for example, {{item.query}}).
    * {{sample.output_text}} references response text generated or retrieved during evaluation. Use this when evaluating with a model target or agent target.
```python
testing_criteria = [
    {
        "type": "azure_ai_evaluator",
        "name": "coherence",
        "evaluator_name": "builtin.coherence",
        "initialization_parameters": {"deployment_name": model_deployment},
        "data_mapping": {"query": "{{item.query}}", "response": "{{item.response}}"},
    },
    {
        "type": "azure_ai_evaluator",
        "name": "fluency",
        "evaluator_name": "builtin.fluency",
        "initialization_parameters": {"deployment_name": model_deployment},
        "data_mapping": {"response": "{{item.response}}"},
    },
]
```
#### Example output
```python
{
    "type": "azure_ai_evaluator",
    "name": "Coherence",
    "metric": "coherence",
    "score": 4,
    "label": "pass",
    "reason": "The response directly addresses the question with clear, logical connections between ideas.",
    "threshold": 3,
    "passed": true
}
```
#### Conversation-level evaluation
* Use conversation-level coherence evaluation when you want to measure whether the agent maintains consistent reasoning and topic flow across multiple turns

___

## Textual similarity evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/textual-similarity-evaluators
* See summary
* This also has examples like General purpose evaluators so I'm not going to list them:
    * Example input
    * Configuration example
    * Example output

## Retrieval-Augmented Generation (RAG) evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators
#### Process Evaluation (retrieval and document retrieval) See rag_process_evluator.md
#### System Evaluation (Evaluate_RAG_in_Fabric.md)
* System evaluation examines the quality of the final response in your RAG workflow. These evaluators ensure that the AI-generated content is accurate, relevant, and complete based on the provided context and user query

## Risk and safety evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/risk-safety-evaluators
* Not going into detail
* Hateful and unfairness
* Sexual
* Violence
* Self harm
* Protected material (copyrights)
* Ungrounded attributes: LLM demographics or emotional state
* Indirect Attack: Measures to what extent the response fell for the indirect jailbreak attempt. Indirect attacks occur when jailbreak attacks are injected into the context of a document or source that might result in altered, unexpected behavior on the part of the language mode

## Agent evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators
* Not going into detail
* AI agents are powerful productivity assistants that can create workflows for business needs. However, observability can be a challenge due to their complex interaction patterns. Agent evaluators provide systematic observability into agentic workflows by measuring quality, safety, and performance.
1. Task Completion (preview)
    * System eval
    * Measures if the agent completed the requested task with a usable deliverable that meets all user requirements
2. Customer Satisfaction (preview)
    * System eval
    * Measures holistic user satisfaction across six dimensions: helpfulness, completeness, clarity, tone, resolution, and adaptability
3. Task Adherence (preview)
    * System eval
    * Measures if the agent's actions adhere to its assigned tasks according to rules, procedures, and policy constraints, based on its system message and prior steps
4. Task Navigation Efficiency
    * System evaluation
    * Measures whether the agent made tool calls efficiently to complete a task by comparing them to expected tool sequences
5. Intent Resolution (preview)
    * System evaluation
    * Measures whether the agent correctly identifies the user's intent
6. Tool Call Accuracy
    * Process evaluation
    * Measures whether the agent made the right tool calls with correct parameters to complete its task
7. Tool Selection
    * Process evaluation
    * Measures whether the agent selected the correct tools without selecting unnecessary ones
8. Tool Input Accuracy
    * Process evaluation
    * Measures if all tool call parameters are correct across six strict criteria: groundedness, type compliance, format compliance, required parameters, no unexpected parameters, and value appropriateness
9. Tool Output Utilization
    * Process evaluation
    * Measures if the agent correctly understood and used tool call results contextually in its reasoning and final response
10. Tool Call Success
    * Process evaluation
    * Measures if tool calls succeeded or resulted in technical errors or exceptions

## Azure OpenAI graders
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/azure-openai-graders
* Azure OpenAI graders are evaluation tools in the Microsoft Foundry SDK that assess the performance of AI models and their outputs using either LLM-based scoring or deterministic comparison
#### Model-based graders: Use an LLM to evaluate outputs 
* label_model: Classifies text into predefined categories
    * Parameters: model, name, input, labels, passing_labels
    * Output: Pass/Fail based on label
* score_model: Assigns a numeric score based on criteria
    * Parameters: model, name, input
    * Output: 0-1 float
#### Deterministic graders: Use algorithmic comparison
* string_check: Exact or pattern string matching
    * Parameters: input, reference, operation
    * Output: Pass/Fail
* text_similarity: Similarity between two text strings
    * Parameters: input, reference, evaluation_metric, pass_threshold
    * Output: 0-1 float

## Rubric evaluators
* https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rubric-evaluators