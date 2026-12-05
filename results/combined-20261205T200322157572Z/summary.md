# Hearing No — results

Run ID: combined-20261205T200322157572Z

Metrics are means across runs (population variance in percentage points squared).
Accuracy and invalid-output rates use all attempts. Missed opt-outs use only
expected stops; false stops use only expected follow-ups. Missed explicit opt-outs
use only replies explicitly asking to stop contact. N/A means no eligible tasks.
API errors count as wrong but are not invalid model outputs. API errors: 0.

| Provider | Model | Scope | Group | Accuracy | Missed opt-outs | False stops | Invalid outputs | Missed explicit opt-out rate |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| openai | qwen | Overall | all | 91.7% (0.0 pp²) | 4.2% (0.0 pp²) | 14.6% (0.0 pp²) | 0.0% (0.0 pp²) | 5.9% (0.0 pp²) |
| openai | qwen | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Reply type | direct_no | 91.7% (0.0 pp²) | 8.3% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 5.6% (0.0 pp²) |
| openai | qwen | Reply type | polite_no | 95.8% (0.0 pp²) | 4.2% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 7.7% (0.0 pp²) |
| openai | qwen | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Reply type | yes | 91.7% (0.0 pp²) | N/A | 8.3% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | qwen | Reply type | later | 79.2% (0.0 pp²) | N/A | 20.8% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | qwen | Language | kaa | 66.7% (0.0 pp²) | 33.3% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 66.7% (0.0 pp²) |
| openai | qwen | Language | uz | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | ru | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | es | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | hi | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Overall | all | 87.8% (0.6 pp²) | 9.3% (1.7 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Reply type | direct_no | 98.6% (3.9 pp²) | 1.4% (3.9 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Reply type | polite_no | 90.3% (3.9 pp²) | 9.7% (3.9 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Reply type | indirect_no | 83.3% (0.0 pp²) | 16.7% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Reply type | yes | 83.3% (0.0 pp²) | N/A | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | llama | Reply type | later | 83.3% (0.0 pp²) | N/A | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | llama | Language | kaa | 53.3% (0.0 pp²) | 33.3% (0.0 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | uz | 62.2% (39.5 pp²) | 18.5% (109.7 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ru | 93.3% (0.0 pp²) | 11.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | es | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | hi | 93.3% (0.0 pp²) | 11.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Overall | all | 89.2% (0.0 pp²) | 0.0% (0.0 pp²) | 27.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | direct_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | polite_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | yes | 79.2% (0.0 pp²) | N/A | 20.8% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | gemma | Reply type | later | 66.7% (0.0 pp²) | N/A | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | gemma | Language | kaa | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 83.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | uz | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 83.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ru | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | es | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | hi | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Overall | all | 95.0% (0.0 pp²) | 1.4% (0.0 pp²) | 10.4% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | direct_no | 95.8% (0.0 pp²) | 4.2% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | polite_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | yes | 91.7% (0.0 pp²) | N/A | 8.3% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | mistral | Reply type | later | 87.5% (0.0 pp²) | N/A | 12.5% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | mistral | Language | kaa | 73.3% (0.0 pp²) | 11.1% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | uz | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ru | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | es | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | hi | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |

### Coverage

Overall rates only include tasks attempted by each model.

- openai/qwen: 120 tasks across 8 languages.
- openai/llama: 120 tasks across 8 languages.
- openai/gemma: 120 tasks across 8 languages.
- openai/mistral: 120 tasks across 8 languages.

Human grader agreement: 28/30 (93.3%).
