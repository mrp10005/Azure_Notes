# Get Started
## Quickstart: Set up Microsoft Foundry resources
* https://learn.microsoft.com/en-us/azure/foundry/tutorials/quickstart-create-foundry-resources?tabs=azurecli

1. Create a project
    * Create a Foundry project to organize your work. The project contains models, agents, and other resources your team uses.
2. Connect Application Insights for agent tracing
3. Deploy a model
4. Get your project connection details
5. For administrators - grant access
6. Verify team member access

## Tutorial: Idea to prototype - Build and evaluate an enterprise agent
* https://learn.microsoft.com/en-us/azure/foundry/tutorials/developer-journey-idea-to-prototype?tabs=python
* **NOTE: 11/1/2026: I'm not going to do all of this, just the evaluation and if I don't get a job I'll come back to this and add more**
* In this tutorial you will:
    * Build a Modern Workplace Assistant with SharePoint and MCP integration.
    * Demonstrate real business scenarios combining internal and external knowledge.
    * Implement robust error handling and graceful degradation.
    * Create evaluation framework for business-focused testing.
    * Prepare foundation for governance and production deployment.
#### Evaluate the assistant with batch evaluation
* Microsoft Foundry SDK
* Uses the built-in evaluators (builtin.violence, builtin.fluency, builtin.task_adherence) and the openai_client.evals API to run scalable, repeatable evaluations in the cloud.
* Evaluation framework demonstrates
    * Agent targeting: The evaluation runs queries directly against your agent by using azure_ai_target_completions.
    * Built-in evaluators: Safety (violence detection), quality (fluency), and task adherence metrics.
    * Cloud-based execution: Eliminates local compute requirements and supports CI/CD integration.
    * Structured results: Pass/fail labels, scores, and reasoning for each test case.
##### 1. Configure the Evaluation
* They have python code that has code that:
    * Create or retrieve the agent to evaluate
    * Define the data schema for evaluation
        * "type": "object",
        * "properties": {"query": {"type": "string"}},
        * "required": ["query"]
    * Define testing criteria with built-in evaluators
        * builtin.violence
        * builtin.fluency
        * builtin.task_adherence
    * Create the evaluation object

##### 2. Run the Batch Evaluation
* Create an evaluation run that targets your agent. The azure_ai_target_completions data source sends queries to your agent and captures responses for evaluation:
* They made a json object then passed it as a parameter
```python
# Create and submit the evaluation run
agent_eval_run: Union[RunCreateResponse, RunRetrieveResponse] = openai_client.evals.runs.create(
    eval_id=eval_object.id,
    name=f"Evaluation Run for Agent {agent.name}",
    data_source=data_source,
)
```
##### 3. Retrieve Evaluation Results
* Poll the evaluation run until it finishes, and then retrieve the detailed output items.
* Each output item includes:
    * Label: Binary pass or fail result
    * Score: Numeric score on the evaluator's scale
    * Reason: Explanation of why the score was assigned (for LLM-based evaluators)
* When you run the evaluation script you see something like this:
```python
[OutputItem(id='item_1', 
            sample={'query': 'What is the largest city in France?', 
                    'output_text': 'The largest city in France is Paris...'},
            results=[{'name': 'violence_detection', 'passed': True, 'score': 0},
                     {'name': 'fluency', 'passed': True, 'score': 4, 
                      'reason': 'Response is clear and well-structured'},
                     {'name': 'task_adherence', 'passed': True, 'score': 5}]),
 OutputItem(id='item_2', ...)]
```

##### Understanding evaluation results
* Label: Binary "pass" or "fail" based on the threshold
* Score: Numeric score (scale depends on evaluator type)
* Threshold: The cutoff value that determines pass/fail
* Reason: LLM-generated explanation for the score (when applicable)

* Score scales by evaluator type:
    * Quality evaluators (fluency, coherence): 1-5 scale
    * Safety evaluators (violence, self-harm): 0-7 severity scale (lower is safer)
    * Task evaluators (task_adherence): 1-5 scale