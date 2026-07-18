# Benchmarks

Evaluation scripts and results for IndicToken.

## Metrics

| Metric | Description |
|---|---|
| **Fertility** | Average tokens per word — lower means the tokenizer covers more of the text per token |
| **Throughput** | Tokens/second on a reference hardware config |
| **Vocabulary coverage** | % of text covered by the vocabulary (UNK rate) |
| **Downstream BLEU** | Impact on translation / NLU tasks when used as the tokenizer |

## Running Benchmarks

```bash
pip install -e ".[dev]"
python benchmarks/run_benchmarks.py
```

## Results

Results will be published here as benchmarks are established.

| Tokenizer | Lang | Fertility | Throughput (tok/s) | UNK % |
|---|---|---|---|---|
| IndicToken (WIP) | hi | — | — | — |
| SentencePiece (mBART) | hi | 1.32 | — | — |
