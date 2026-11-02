# Observability
## Observability in generative AI
* https://learn.microsoft.com/en-us/azure/foundry/concepts/observability
* Observability enables teams to measure and improve both the quality and safety of AI outputs throughout the development lifecycle - from model selection through production monitoring.
#### What is observability?
* AI observability refers to the ability to monitor, understand, and troubleshoot AI systems throughout their lifecycle. You can trace, evaluate, integrate automated quality gates into CI/CD pipelines, and collect signals such as evaluation metrics, logs, traces, and model outputs to gain visibility into performance, quality, safety, and operational health.
#### Core observability capabilities
1. Evaluation
    * Evaluation measures the quality, safety, and reliability of model and agent outputs throughout development and production. You can evaluate existing datasets, generate responses from test inputs, evaluate production traces, or simulate conversations.
    * Microsoft Foundry provides built-in evaluators including:
        * General-purpose quality metrics
            * coherence
            * fluency
        * RAG-specific metrics
            * Groundedness
            * Relevance
        * Safety and security
            * hate/unfairness
            * violence
            * protected materials
2. Monitoring
* Production monitoring ensures your deployed AI applications maintain quality and performance in real-world conditions.
* Integrated with Azure Monitor Application Insights, Microsoft Foundry delivers real-time dashboards tracking operational metrics, token consumption, latency, error rates, and quality scores
3. Tracing
* Captures the execution flow of AI applications, providing visibility into LLM calls, tool invocations, agent decisions, and inter-service dependencies.
* Built on OpenTelemetry standards and integrated with Azure Monitor Application Insights, tracing enables debugging complex agent behaviors, identifying performance bottlenecks, and understanding multi-step reasoning chains.
#### What are evaluators?
* Evaluators integrate into each stage of the AI lifecycle to ensure reliability, safety, and effectiveness.

#### Enterprise GenAIOps Lifecycle
![enterprise_genaiops_lifecycle](../images/enterprise_genaiops_lifecycle.png "enterprise_genaiops_lifecycle")

#### The three stages of AI application lifecycle evaluation
1. Base model selection
    * Select the right foundation model by comparing quality, task performance, ethical considerations, and safety profiles across different models.
2. Pre-production evaluation
* This stage validates performance through evaluation datasets, identifies edge cases, assesses robustness, and measures key metrics including task adherence, groundedness, relevance, and safety.
* Steps 2-6: Test an updated/largest dataset
* Steps 3-6: Tune evaluators to align better with human feedback
* Use the Foundry portal evaluation wizard or Foundry SDK and view results in the Foundry portal.
* AI red teaming agent simulates complex attacks to identify safety and security vulnerabilities before deployment. Best used with human-in-the-loop processes.
    1. Select Evaluation Target
        * Choose the models, datasets, or application endpoints you want to evaluate pre-production
    2. Prepare Test Data
        * Bring data customized to your use case or gnerate synthesized data using Azure AI Simulation tools.
    3. Identify Evaluators
        * Select quality & performance, safety & risk or custom evaluators that best suit your use case
    4. Run Evaluation
        * Run evaluations locally or remotely in the cloud
    5. Analyze Results
        * Establish a baseline or compare results of previous evaluator runs
    6. Make revisions
        * Refine model behavior, evaluator parameters or test data to achieve desired results.
3. Post-production monitoring
* Continuous monitoring 
* Operational metrics: Regular measurement of key AI agent operational metrics
* Continuous evaluation: Quality and safety evaluation of production traffic at a sampled rate
* Scheduled evaluation: Scheduled quality and safety evaluation using test datasets to detect system drift
* Scheduled red teaming: Scheduled adversarial testing to probe for safety and security vulnerabilities
* Azure Monitor alerts: Notifications when outputs fail quality thresholds or produce harmful content