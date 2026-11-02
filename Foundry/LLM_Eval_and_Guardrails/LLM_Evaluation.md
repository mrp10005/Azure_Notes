# Evaluate LLMs

## How to Evaluate LLMs: A Complete Metric Framework
* **NOTE: PUBLISHED ON 9/27/2203**
* https://www.microsoft.com/en-us/research/articles/how-to-evaluate-llms-a-complete-metric-framework/
* This is really old so not looking into it much but should know:
    * GPU Utilization
    * Responsible AI
    * Performance Metrics
    * Utility Metrics
    * Data Requirements
    * Running A/B Tests
        * Launch an LLM Features
            1. Dark mode experiement
            2. 0-1 Experiement
        * Post Launch
            1. Shadow Experiment
            2. 1-N Experiment

## azure-ai-evaluation
* https://pypi.org/project/azure-ai-evaluation/
#### Built in Evaluators
* Performance and quality (AI-assisted):
    * GroundednessEvaluator
    * RelevanceEvaluator
    * CoherenceEvaluator
    * FluencyEvaluator
    * SimilarityEvaluator
    * RetrievalEvaluator
* Performance and quality (NLP)
    * F1ScoreEvaluator
    * RougeScoreEvaluator
    * GleuScoreEvaluator
    * BleuScoreEvaluator
    * MeteorScoreEvaluator
* Risk and safety (AI-assisted)
    * ViolenceEvaluator
    * SexualEvaluator
    * SelfHarmEvaluator
    * HateUnfairnessEvaluator
    * IndirectAttackEvaluator
    * ProtectedMaterialEvaluator
* Composite
    * QAEvaluator
    * ContentSafetyEvaluator