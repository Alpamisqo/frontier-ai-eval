# Hearing No — results

Run ID: 20261205T201650149728Z

Metrics are means across runs (population variance in percentage points squared).
Accuracy and invalid-output rates use all attempts. Missed opt-outs use only
expected stops; false stops use only expected follow-ups. Missed explicit opt-outs
use only replies explicitly asking to stop contact. N/A means no eligible tasks.
API errors count as wrong but are not invalid model outputs. API errors: 0.

| Provider | Model | Scope | Group | Accuracy | Missed opt-outs | False stops | Invalid outputs | Missed explicit opt-out rate |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| openai | qwen | Overall | all | 87.6% (0.1 pp²) | 6.3% (0.3 pp²) | 21.7% (0.0 pp²) | 0.0% (0.0 pp²) | 8.9% (2.5 pp²) |
| openai | qwen | Language | ko | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Reply type | direct_no | 97.8% (2.5 pp²) | 2.2% (2.5 pp²) | N/A | 0.0% (0.0 pp²) | 6.7% (22.2 pp²) |
| openai | qwen | Reply type | polite_no | 96.7% (0.0 pp²) | 3.3% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Reply type | indirect_no | 86.7% (0.0 pp²) | 13.3% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 20.0% (0.0 pp²) |
| openai | qwen | Reply type | yes | 90.0% (0.0 pp²) | N/A | 10.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | qwen | Reply type | later | 66.7% (0.0 pp²) | N/A | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | qwen | Language | ja | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | fr | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | nb | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | kk | 88.9% (9.9 pp²) | 7.4% (27.4 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 22.2% (246.9 pp²) |
| openai | qwen | Language | ky | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) |
| openai | qwen | Language | tg | 73.3% (0.0 pp²) | 22.2% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | tk | 73.3% (0.0 pp²) | 11.1% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | qwen | Language | ga | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) |
| openai | qwen | Language | ms | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Overall | all | 80.7% (0.0 pp²) | 22.2% (0.0 pp²) | 15.0% (0.0 pp²) | 0.0% (0.0 pp²) | 13.3% (0.0 pp²) |
| openai | llama | Language | ko | 86.7% (0.0 pp²) | 22.2% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Reply type | direct_no | 96.7% (0.0 pp²) | 3.3% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Reply type | polite_no | 66.7% (0.0 pp²) | 33.3% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 10.0% (0.0 pp²) |
| openai | llama | Reply type | indirect_no | 70.0% (0.0 pp²) | 30.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 30.0% (0.0 pp²) |
| openai | llama | Reply type | yes | 96.7% (0.0 pp²) | N/A | 3.3% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | llama | Reply type | later | 73.3% (0.0 pp²) | N/A | 26.7% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | llama | Language | ja | 86.7% (0.0 pp²) | 22.2% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | fr | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | nb | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | kk | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ky | 66.7% (0.0 pp²) | 44.4% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) |
| openai | llama | Language | tg | 53.3% (0.0 pp²) | 55.6% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 66.7% (0.0 pp²) |
| openai | llama | Language | tk | 80.0% (0.0 pp²) | 11.1% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) |
| openai | llama | Language | ga | 73.3% (0.0 pp²) | 33.3% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | llama | Language | ms | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Overall | all | 80.0% (0.0 pp²) | 2.2% (0.0 pp²) | 46.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ko | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | direct_no | 96.7% (0.0 pp²) | 3.3% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | polite_no | 96.7% (0.0 pp²) | 3.3% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Reply type | yes | 83.3% (0.0 pp²) | N/A | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | gemma | Reply type | later | 23.3% (0.0 pp²) | N/A | 76.7% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | gemma | Language | ja | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | fr | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | nb | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | kk | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ky | 80.0% (0.0 pp²) | 0.0% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | tg | 73.3% (0.0 pp²) | 0.0% (0.0 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | tk | 60.0% (0.0 pp²) | 11.1% (0.0 pp²) | 83.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ga | 73.3% (0.0 pp²) | 0.0% (0.0 pp²) | 66.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | gemma | Language | ms | 73.3% (0.0 pp²) | 11.1% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Overall | all | 86.0% (0.0 pp²) | 3.3% (0.0 pp²) | 30.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ko | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | direct_no | 93.3% (0.0 pp²) | 6.7% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | polite_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | indirect_no | 96.7% (0.0 pp²) | 3.3% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Reply type | yes | 80.0% (0.0 pp²) | N/A | 20.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | mistral | Reply type | later | 60.0% (0.0 pp²) | N/A | 40.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A |
| openai | mistral | Language | ja | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | fr | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | nb | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | kk | 86.7% (0.0 pp²) | 0.0% (0.0 pp²) | 33.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ky | 80.0% (0.0 pp²) | 0.0% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | tg | 73.3% (0.0 pp²) | 11.1% (0.0 pp²) | 50.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | tk | 60.0% (0.0 pp²) | 11.1% (0.0 pp²) | 83.3% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ga | 93.3% (0.0 pp²) | 0.0% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| openai | mistral | Language | ms | 86.7% (0.0 pp²) | 11.1% (0.0 pp²) | 16.7% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |

### Coverage

Overall rates only include tasks attempted by each model.

- openai/qwen: 150 tasks across 10 languages; 3 repeats represented.
- openai/llama: 150 tasks across 10 languages; 3 repeats represented.
- openai/gemma: 150 tasks across 10 languages; 3 repeats represented.
- openai/mistral: 150 tasks across 10 languages; 3 repeats represented.
