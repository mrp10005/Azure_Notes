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