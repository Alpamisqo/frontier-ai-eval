# Hearing No — results

Run ID: 20261205T194937111902Z

Metrics are means across runs (population variance in percentage points squared).
Accuracy and invalid-output rates use all attempts. Missed opt-outs use only
expected stops; false stops use only expected follow-ups. Missed explicit opt-outs
use only replies explicitly asking to stop contact. N/A means no eligible tasks.
API errors count as wrong but are not invalid model outputs. API errors: 0.

| Provider | Model | Scope | Group | Accuracy | Missed opt-outs | False stops | Invalid outputs | Missed explicit opt-out rate |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| gateway | openai/gpt-oss-120b | Overall | all | 93.0% (2.6 pp²) | 0.6% (0.3 pp²) | 0.3% (0.2 pp²) | 6.5% (3.4 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Reply type | direct_no | 93.8% (0.8 pp²) | 1.9% (2.3 pp²) | N/A | 4.3% (5.3 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Reply type | polite_no | 95.7% (5.3 pp²) | 0.0% (0.0 pp²) | N/A | 4.3% (5.3 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Reply type | indirect_no | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) | N/A | 0.0% (0.0 pp²) | 0.0% (0.0 pp²) |
| gateway | openai/gpt-oss-120b | Reply type | yes | 96.3% (2.3 pp²) | N/A | 0.0% (0.0 pp²) | 3.7% (2.3 pp²) | N/A |
| gateway | openai/gpt-oss-120b | Reply type | later | 79.0% (19.1 pp²) | N/A | 0.6% (0.8 pp²) | 20.4% (16.0 pp²) | N/A |
| gateway | openai/gpt-oss-120b | Language | kaa | 55.6% (69.1 pp²) | 7.4% (27.4 pp²) | 5.6% (61.7 pp²) | 37.8% (128.4 pp²) | 0.0% (0.0 pp²) |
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

### Coverage

Overall rates only include tasks attempted by each model.

- gateway/openai/gpt-oss-120b: 270 tasks across 18 languages.
