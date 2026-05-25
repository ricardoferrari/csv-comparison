# CSV Ranking Comparison Tool

A Python script that compares two CSV ranking files to verify consistency, ignoring row order and handling different column naming conventions.

## Requirements

- Python 3.x
- pandas

Install dependencies:

```bash
pip install pandas
```

## Usage

```bash
python compare.py
```

By default, the script compares `ranking_original.csv` against `ranking_generated.csv`. To compare different files, call the function directly:

```python
validate_ranking_ignore_order("your_original.csv", "your_generated.csv")
```

## Input Files

The script accepts two CSV formats:

**Original format** (lowercase columns):
```
nome, acertos, pontos, posicao
```

**Generated format** (title-case columns):
```
Posicao, Competidor, Pontos, Acertos_em_cheio, Lideranca, Campeao_da_rodada
```

Column names are automatically normalized before comparison.

## Output

The script prints three sections:

### PLAYER CHECK
Lists players present in one file but not the other:
- **Missing players** — in original but not in generated
- **Extra players** — in generated but not in original

### VALUE CHECK
Compares `Pontos`, `Acertos_em_cheio`, `Lideranca`, and `Campeao_da_rodada` for each matched player. Only columns present in both files are compared.

### FINAL RESULT
- `✅ Rankings are CONSISTENT` — no missing/extra players and no value mismatches
- `❌ Rankings are NOT consistent` — differences were found

## Example Output

```
=== PLAYER CHECK ===
Missing players: 0
Extra players: 0

=== VALUE CHECK ===
Total value mismatches: 1

Enzo Reis | Pontos: 538 != 561

=== FINAL RESULT ===
❌ Rankings are NOT consistent
```

## Notes

- Player matching is exact (case-sensitive). Name spelling differences will show up as missing/extra players rather than mismatches.
- Up to 10 items are displayed per section to keep output concise.
- Columns not present in the original file (e.g. `Lideranca`, `Campeao_da_rodada`) are skipped automatically.
