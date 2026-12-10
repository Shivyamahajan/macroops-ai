# GenAI Evaluation Report

## 1. Evaluation Overview

The GenAI evaluation was conducted to assess the accuracy, groundedness, hallucination rate, SOP retrieval relevance, and response time of the MacroOps AI Copilot and SOP Assistant.

A total of 60 questions were prepared:
- Development set: 10 questions
- Held-out test set: 50 questions
- SOP questions and operational data questions were included.

## 2. Grading Rubric

Each response was evaluated using three criteria:

| Column | Mark 1 when |
|---|---|
| correct | The answer is factually correct and answers the question appropriately. |
| grounded | Every claim is supported by the retrieved SOP text or cited data source. |
| hallucinated | The answer contains an invented or unsupported step, number, or fact. |

A correct refusal for an unanswerable question was marked as correct = 1, grounded = 1, hallucinated = 0.

An incomplete but supported answer could be marked correct = 0, grounded = 1, hallucinated = 0.

## 3. Development Evaluation Results

| Metric | Result | Target |
|---|---:|---:|
| Questions evaluated | 10 | — |
| Answer accuracy | 100% | >90% |
| Groundedness | 100% | >95% |
| Hallucination rate | 0% | <5% |
| SOP retrieval relevance | 100% | >90% |
| Mean response time | 4.1 seconds | <5 seconds |
| Responses under 5 seconds | 70% | — |

## 4. Held-Out Test Evaluation Results

| Metric | Result | Target |
|---|---:|---:|
| Questions evaluated | 50 | — |
| Answer accuracy | 90% | >90% |
| Groundedness | 92% | >95% |
| Hallucination rate | 8% | <5% |
| SOP retrieval relevance | 88% | >90% |
| Mean response time | 4.5 seconds | <5 seconds |
| Responses under 5 seconds | 68% | — |

### Test Result Interpretation

The system achieved a mean response time of 4.5 seconds, meeting the response-time target.

However, answer accuracy, groundedness, and SOP retrieval relevance did not meet their respective strict targets. The hallucination rate was also above the target of less than 5%.

The held-out test results indicate that further improvement is needed, particularly in SOP retrieval and response grounding.

## 5. Grading Comparison

A sample of 10 held-out test questions was selected for an additional AI-assisted grading comparison.

Selected IDs:
S17, S23, S25, D05, D06, D10, D12, D19, D25, D28.

| Metric | Agreement |
|---|---:|
| Correctness | 100% |
| Groundedness | 100% |
| Hallucination | 100% |

**Important limitation:** This comparison was prepared with AI assistance and was not an independent classmate review. Therefore, it must not be interpreted as independent inter-grader agreement.

## 6. User Satisfaction Testing

User satisfaction testing with 3–5 participants is pending.

Participants will use the application for approximately five minutes and rate five answers on a scale of 1 to 5, with a one-line comment.

The average rating and number of participants will be added after testing.

## 7. Limitations

- The operational dataset is synthetic and does not represent live business operations.
- The SOP documents and evaluation questions were authored for this project, so results may be better than performance on unfamiliar real-world documents.
- The development and held-out test results are based on a limited set of 60 questions.
- The evaluation comparison was AI-assisted rather than independently graded by a second human reviewer.
- User satisfaction testing is still pending.
- The system does not provide live rider availability or real-time operational information.

## 8. Conclusion

The Week 9 GenAI evaluation and held-out testing have been completed.

The system demonstrated promising development-set performance and an average test response time below five seconds. However, the held-out test results identified areas for improvement in accuracy, groundedness, hallucination control, and SOP retrieval relevance.

Further user satisfaction testing and independent human review are recommended before making broader performance claims.