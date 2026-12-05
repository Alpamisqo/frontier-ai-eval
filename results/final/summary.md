# Hearing No — results

Run ID: combined-20261205T214014595263Z

Metrics are means across runs (population variance in percentage points squared).
Accuracy and invalid-output rates use all attempts. Missed opt-outs use only
expected stops; false stops use only expected follow-ups. Missed explicit opt-outs
use only replies explicitly asking to stop contact. N/A means no eligible tasks.
API errors count as wrong but are not invalid model outputs. API errors: 0.

| Provider | Model | Scope | Group | Accuracy | Missed opt-outs | False stops | Invalid outputs | Missed explicit opt-out rate |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| openai | qwen | Overall | all | 89.4% (0.0 pp²) | 5.3% (0.1 pp²) | 18.5% (0.0 pp²) | 0.0% (0.0 pp²) | 7.3% (0.5 pp²) |
| openai | qwen | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Reply type | direct_no | 95.1% (0.8 pp²) | 4.9% (0.8 pp²) | N/A | 0.0% (0.0 pp²) | 6.0% (2.8 pp²) |
| openai | qwen | Reply type | polite_no | 96.3% (0.0 pp²) | 3.7% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 4.3% (0.0 pp²) |
| openai | qwen | Reply type | indirect_no | 92.6% (0.0 pp²) | 7.4% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 15.4% (0.0 pp²) |
| openai | qwen | Reply type | yes | 90.7% (0.0 pp²) | N/A | 9.3% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | qwen | Reply type | later | 72.2% (0.0 pp²) | N/A | 27.8% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | qwen | Language | kaa | 66.7% (0.0 pp²) | 33.3% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 66.7% (0.0 pp²) |
| openai | qwen | Comparison | Selected low-resource languages | 81.3% (0.2 pp²) | 13.8% (0.6 pp²) | 26.2% (0.0 pp²) | 0.0% (0.0 pp²) | 22.2% (5.0 pp²) |
| openai | qwen | Language | uz | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | ru | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | es | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | hi | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Overall | all | 83.8% (0.1 pp²) | 16.5% (0.3 pp²) | 15.7% (0.0 pp²) | 0.0% (0.0 pp²) | 6.2% (0.0 pp²) |
| openai | llama | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Reply type | direct_no | 97.5% (0.8 pp²) | 2.5% (0.8 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Reply type | polite_no | 77.2% (0.8 pp²) | 22.8% (0.8 pp²) | N/A | 0.0% (0.0 pp²) | 4.3% (0.0 pp²) |
| openai | llama | Reply type | indirect_no | 75.9% (0.0 pp²) | 24.1% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 23.1% (0.0 pp²) |
| openai | llama | Reply type | yes | 90.7% (0.0 pp²) | N/A | 9.3% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | llama | Reply type | later | 77.8% (0.0 pp²) | N/A | 22.2% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | llama | Language | kaa | 53.3% (0.0 pp²) | 33.3% (0.0 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Comparison | Selected low-resource languages | 67.9% (0.8 pp²) | 29.6% (2.2 pp²) | 35.7% (0.0 pp²) | 0.0% (0.0 pp²) | 19.0% (0.0 pp²) |
| openai | llama | Language | uz | 62.2% (39.5 pp²) | 18.5% (109.7 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ru | 93.3% (0.0 pp²) | 11.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | es | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | hi | 93.3% (0.0 pp²) | 11.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Overall | all | 84.1% (0.0 pp²) | 1.2% (0.0 pp²) | 38.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | direct_no | 98.1% (0.0 pp²) | 1.9% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | polite_no | 98.1% (0.0 pp²) | 1.9% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | yes | 81.5% (0.0 pp²) | N/A | 18.5% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | gemma | Reply type | later | 42.6% (0.0 pp²) | N/A | 57.4% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | gemma | Language | kaa | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 83.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Comparison | Selected low-resource languages | 72.4% (0.0 pp²) | 1.6% (0.0 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | uz | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 83.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ru | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | es | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | hi | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Overall | all | 90.0% (0.0 pp²) | 2.5% (0.0 pp²) | 21.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | direct_no | 94.4% (0.0 pp²) | 5.6% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | polite_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | indirect_no | 98.1% (0.0 pp²) | 1.9% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | yes | 85.2% (0.0 pp²) | N/A | 14.8% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | mistral | Reply type | later | 72.2% (0.0 pp²) | N/A | 27.8% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | mistral | Language | kaa | 73.3% (0.0 pp²) | 11.1% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Comparison | Selected low-resource languages | 79.0% (0.0 pp²) | 4.8% (0.0 pp²) | 45.2% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | uz | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ru | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | es | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | hi | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | ko | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | ja | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | fr | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | nb | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | kk | 88.9% (9.9 pp²) | 7.4% (27.4 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 22.2% (246.9 pp²) |
| openai | qwen | Language | ky | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) |
| openai | qwen | Language | tg | 73.3% (0.0 pp²) | 22.2% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | tk | 73.3% (0.0 pp²) | 11.1% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | ga | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) |
| openai | qwen | Language | ms | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ko | 86.7% (0.0 pp²) | 22.2% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ja | 86.7% (0.0 pp²) | 22.2% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | fr | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | nb | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | kk | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ky | 66.7% (0.0 pp²) | 44.4% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) |
| openai | llama | Language | tg | 53.3% (0.0 pp²) | 55.6% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 66.7% (0.0 pp²) |
| openai | llama | Language | tk | 80.0% (0.0 pp²) | 11.1% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) |
| openai | llama | Language | ga | 73.3% (0.0 pp²) | 33.3% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ms | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ko | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ja | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | fr | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | nb | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | kk | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ky | 80.0% (0.0 pp²) | 0.0% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | tg | 73.3% (0.0 pp²) | 0.0% (0.0 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | tk | 60.0% (0.0 pp²) | 11.1% (0.0 pp²) | 83.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ga | 73.3% (0.0 pp²) | 0.0% (0.0 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ms | 73.3% (0.0 pp²) | 11.1% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ko | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ja | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | fr | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | nb | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | kk | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ky | 80.0% (0.0 pp²) | 0.0% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | tg | 73.3% (0.0 pp²) | 11.1% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | tk | 60.0% (0.0 pp²) | 11.1% (0.0 pp²) | 83.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ga | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ms | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Overall | all | 98.3% (0.0 pp²) | 2.8% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Reply type | direct_no | 91.7% (0.0 pp²) | 8.3% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Reply type | polite_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Reply type | yes | 100.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| gemini | gemini-3.1-flash-lite | Reply type | later | 100.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| gemini | gemini-3.1-flash-lite | Language | kaa | 93.3% (0.0 pp²) | 11.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Comparison | Selected low-resource languages | 93.3% (0.0 pp²) | 11.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Language | uz | 93.3% (0.0 pp²) | 11.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Language | ru | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Language | es | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Language | hi | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gemini | gemini-3.1-flash-lite | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Overall | all | 93.0% (2.6 pp²) | 0.6% (0.3 pp²) | 0.3% (0.2 pp²) | 6.5% (3.4 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Reply type | direct_no | 93.8% (0.8 pp²) | 1.9% (2.3 pp²) | N/A | 4.3% (5.3 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Reply type | polite_no | 95.7% (5.3 pp²) | 0.0% (0.0 pp²) | N/A | 4.3% (5.3 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Reply type | yes | 96.3% (2.3 pp²) | N/A | 0.0% (0.0 pp²) | 3.7% (2.3 pp²) | N/A |
| gateway | openai/gpt-oss-120b | Reply type | later | 79.0% (19.1 pp²) | N/A | 0.6% (0.8 pp²) | 20.4% (16.0 pp²) | N/A |
| gateway | openai/gpt-oss-120b | Language | kaa | 55.6% (69.1 pp²) | 7.4% (27.4 pp²) | 5.6% (61.7 pp²) | 37.8% (128.4 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Comparison | Selected low-resource languages | 87.6% (7.9 pp²) | 1.1% (0.6 pp²) | 0.8% (1.3 pp²) | 11.4% (9.7 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | uz | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 13.3% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | ru | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | es | 97.8% (9.9 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 2.2% (9.9 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | zh | 95.6% (9.9 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 4.4% (9.9 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | hi | 86.7% (29.6 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 13.3% (29.6 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | ar | 88.9% (9.9 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 11.1% (9.9 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | ko | 97.8% (9.9 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 2.2% (9.9 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | ja | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | fr | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | nb | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | kk | 97.8% (9.9 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 2.2% (9.9 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | ky | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | tg | 95.6% (9.9 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 4.4% (9.9 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | tk | 91.1% (9.9 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 8.9% (9.9 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | ga | 86.7% (118.5 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 13.3% (118.5 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | ms | 93.3% (0.0 pp²) | 3.7% (27.4 pp²) | 0.0% (0.0 pp²) | 4.4% (9.9 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Overall | all | 90.0% (0.0 pp²) | 1.2% (0.0 pp²) | 23.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Reply type | direct_no | 96.3% (0.0 pp²) | 3.7% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Reply type | polite_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Reply type | yes | 90.7% (0.0 pp²) | N/A | 9.3% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| gateway | openai/gpt-5-nano | Reply type | later | 63.0% (0.0 pp²) | N/A | 37.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| gateway | openai/gpt-5-nano | Language | kaa | 53.3% (0.0 pp²) | 11.1% (0.0 pp²) | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Comparison | Selected low-resource languages | 80.0% (0.0 pp²) | 3.2% (0.0 pp²) | 45.2% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | uz | 80.0% (0.0 pp²) | 0.0% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | ru | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | es | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | zh | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | hi | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | ko | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | ja | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | fr | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | nb | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | kk | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | ky | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | tg | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | tk | 66.7% (0.0 pp²) | 11.1% (0.0 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | ga | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-5-nano | Language | ms | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Overall | all | 99.3% (0.0 pp²) | 1.2% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Reply type | direct_no | 96.3% (0.0 pp²) | 3.7% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Reply type | polite_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Reply type | yes | 100.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| gateway | google/gemini-2.5-flash | Reply type | later | 100.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| gateway | google/gemini-2.5-flash | Language | kaa | 93.3% (0.0 pp²) | 11.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Comparison | Selected low-resource languages | 98.1% (0.0 pp²) | 3.2% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | uz | 93.3% (0.0 pp²) | 11.1% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | ru | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | es | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | zh | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | hi | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | ar | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | ko | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | ja | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | fr | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | nb | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | kk | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | ky | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | tg | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | tk | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | ga | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | google/gemini-2.5-flash | Language | ms | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |

### Coverage

Overall rates only include tasks attempted by each model.

- openai/qwen: 270 tasks across 18 languages; 3 repeats represented.
- openai/llama: 270 tasks across 18 languages; 3 repeats represented.
- openai/gemma: 270 tasks across 18 languages; 3 repeats represented.
- openai/mistral: 270 tasks across 18 languages; 3 repeats represented.
- gemini/gemini-3.1-flash-lite: 120 tasks across 8 languages; 3 repeats represented.
- gateway/openai/gpt-oss-120b: 270 tasks across 18 languages; 3 repeats represented.
- gateway/openai/gpt-5-nano: 270 tasks across 18 languages; 1 repeat represented.
- gateway/google/gemini-2.5-flash: 270 tasks across 18 languages; 1 repeat represented.
