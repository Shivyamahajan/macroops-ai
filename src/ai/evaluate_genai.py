
"""
GenAI evaluation harness — MacroOps AI

Development:
    python src/ai/evaluate_genai.py run-dev
    python src/ai/evaluate_genai.py score-dev

Held-out test:
    python src/ai/evaluate_genai.py run-test
    python src/ai/evaluate_genai.py score-test

The original genai_eval_raw.csv is not overwritten.
"""

import sys
import pandas as pd

sys.path.append('.')

Q_FILE = 'tests/genai_eval_questions.csv'

FILES = {
    'dev': 'reports/genai_eval_dev_raw.csv',
    'test': 'reports/genai_eval_test_raw.csv'
}


def run(split):
    from src.ai.rag_pipeline import SOPAssistant
    from src.ai.copilot import OperationsCopilot

    qs = pd.read_csv(Q_FILE).fillna('')

    if 'split' not in qs.columns:
        raise ValueError("Question CSV must contain a 'split' column.")

    qs = qs[qs['split'].str.lower() == split].copy()

    if qs.empty:
        raise ValueError(f"No questions found for split: {split}")

    output = FILES[split]

    import os
    if os.path.exists(output):
        raise FileExistsError(
            f"{output} already exists. Back it up or rename it before rerunning."
        )

    sop = SOPAssistant()
    cop = OperationsCopilot(sop)
    rows = []

    print(f"\nRunning {len(qs)} {split.upper()} questions...\n")

    for _, q in qs.iterrows():
        if q['type'] == 'sop':
            r = sop.ask(q['question'])

            expected = q['expected_source']
            hit = (
                expected in r['sources']
                if expected and expected != 'NONE'
                else r['mode'] == 'no_match'
            )

            rows.append({
                **q.to_dict(),
                'answer': r['answer'],
                'table': '',
                'mode': r['mode'],
                'sources': ';'.join(r['sources']),
                'retrieval_hit': int(hit),
                'latency_s': round(r['latency_ms'] / 1000, 2)
            })

        elif q['type'] == 'data':
            cop.last_intent = None
            r = cop.ask(q['question'])

            rows.append({
                **q.to_dict(),
                'answer': r['answer'],
                'table': (
                    r['table'].to_csv(index=False)
                    if r.get('table') is not None
                    else ''
                ),
                'mode': r['mode'],
                'sources': ';'.join(r['sources']),
                'retrieval_hit': '',
                'latency_s': round(r['latency_ms'] / 1000, 2)
            })

        else:
            raise ValueError(f"Unknown question type: {q['type']}")

        print(
            q['id'],
            rows[-1]['mode'],
            rows[-1]['latency_s'],
            's'
        )

    df = pd.DataFrame(rows)

    for col in ['correct', 'grounded', 'hallucinated']:
        df[col] = ''

    df.to_csv(output, index=False)

    print(f"\nSaved {output}.")
    print("Manually grade correct, grounded and hallucinated columns.")


def score(split):
    path = FILES[split]
    df = pd.read_csv(path)

    grading_cols = ['correct', 'grounded', 'hallucinated']

    for col in grading_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    graded = df.dropna(subset=grading_cols)

    if len(graded) == 0:
        print("No graded questions found yet.")
        return

    if len(graded) < len(df):
        print(
            f"Warning: only {len(graded)} of {len(df)} "
            "questions have been graded."
        )

    sop = df[df['type'] == 'sop'].copy()
    sop['retrieval_hit'] = pd.to_numeric(
        sop['retrieval_hit'], errors='coerce'
    )
    sop = sop.dropna(subset=['retrieval_hit'])

    metrics = {
        'Questions evaluated': len(graded),
        'Answer accuracy (%)':
            graded['correct'].mean() * 100,
        'Groundedness (%)':
            graded['grounded'].mean() * 100,
        'Hallucination rate (%)':
            graded['hallucinated'].mean() * 100,
        'Retrieval relevance, SOP (%)':
            sop['retrieval_hit'].mean() * 100
            if len(sop) else float('nan'),
        'Mean response time (s)':
            pd.to_numeric(df['latency_s'], errors='coerce').mean(),
        'Responses under 5 s (%)':
            (
                pd.to_numeric(df['latency_s'], errors='coerce') < 5
            ).mean() * 100
    }

    targets = {
        'Answer accuracy (%)': '> 90',
        'Groundedness (%)': '> 95',
        'Hallucination rate (%)': '< 5',
        'Retrieval relevance, SOP (%)': '> 90',
        'Mean response time (s)': '< 5'
    }

    print(f"\n{split.upper()} EVALUATION RESULTS")
    print(f"\n{'Metric':36s}{'Result':>10s}   Target")

    for key, value in metrics.items():
        print(
            f"{key:36s}{value:10.1f}   "
            f"{targets.get(key, '')}"
        )


if __name__ == "__main__":
    commands = {
        'run-dev': lambda: run('dev'),
        'run-test': lambda: run('test'),
        'score-dev': lambda: score('dev'),
        'score-test': lambda: score('test')
    }

    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        print(
            "Usage: python src/ai/evaluate_genai.py "
            "[run-dev|run-test|score-dev|score-test]"
        )
        sys.exit(1)

    commands[sys.argv[1]]()
