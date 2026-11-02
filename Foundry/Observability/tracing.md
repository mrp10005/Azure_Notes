# Tracing

## Agent tracing overview
* https://learn.microsoft.com/en-us/azure/foundry/observability/concepts/trace-agent-concept
* Microsoft Foundry provides an observability platform for monitoring and tracing AI agents. It captures key details during an agent run, such as inputs, outputs, tool usage, retries, latencies, and costs
#### OpenTelemetry in Foundry
* OpenTelemetry (OTel) provides standardized protocols for collecting and routing telemetry data.
#### Trace key concepts
* Traces: Capture the journey of a request or workflow through your application by recording events and state changes (function calls, values, system events)
* Spans: Building blocks of traces, representing single operations within a trace. Each span captures start and end times, attributes, and can be nested to show hierarchical relationships, so you can see the full call stack and sequence of operations.
* Attributes: Attributes are key-value pairs attached to traces and spans, providing contextual metadata such as function parameters, return values, or custom annotations. These enrich trace data, making it more informative and useful for analysis.
* Semantic conventions: OpenTelemetry defines semantic conventions to standardize names and formats for trace data attributes, making it easier to interpret and analyze across tools and platforms. To learn more, see the OpenTelemetry GenAI semantic conventions.
* Trace exporters: Trace exporters send trace data to backend systems for storage and analysis. In Foundry, traces are stored in **Azure Monitor Application Insights.**
#### tracing captures:
* User inputs and agent outputs.
* Tool usage, including tool calls and results.
* Token consumption.
* Time signals such as duration and latency.