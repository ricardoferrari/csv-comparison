import pandas as pd

def validate_ranking_ignore_order(file_original, file_generated):
    df_orig = pd.read_csv(file_original)
    df_gen = pd.read_csv(file_generated)

    # Normalize column names (optional safety)
    df_orig.columns = df_orig.columns.str.strip()
    df_gen.columns = df_gen.columns.str.strip()

    # Rename original CSV columns to match generated CSV
    df_orig.rename(columns={
        "nome": "Competidor",
        "pontos": "Pontos",
        "acertos": "Acertos_em_cheio",
        "posicao": "Posicao"
    }, inplace=True)

    # Use Competidor as key
    key = "Competidor"

    orig_set = set(df_orig[key])
    gen_set = set(df_gen[key])

    print("=== PLAYER CHECK ===")

    missing = orig_set - gen_set
    extra = gen_set - orig_set

    print(f"Missing players: {len(missing)}")
    if missing:
        print(list(missing)[:10])

    print(f"Extra players: {len(extra)}")
    if extra:
        print(list(extra)[:10])

    print("\n=== VALUE CHECK ===")

    # Merge by player name
    merged = pd.merge(
        df_orig,
        df_gen,
        on=key,
        how="inner",
        suffixes=("_orig", "_gen"),
        validate="one_to_one"
    )

    mismatches = []

    all_cols = ["Pontos", "Acertos_em_cheio", "Lideranca", "Campeao_da_rodada"]
    cols_to_check = [c for c in all_cols if c in df_orig.columns and c in df_gen.columns]

    for col in cols_to_check:
        col_orig = f"{col}_orig"
        col_gen = f"{col}_gen"

        diff = merged[merged[col_orig].fillna(0) != merged[col_gen].fillna(0)]

        if not diff.empty:
            for _, row in diff.iterrows():
                mismatches.append({
                    "Competidor": row[key],
                    "Campo": col,
                    "Original": row[col_orig],
                    "Gerado": row[col_gen]
                })

    print(f"Total value mismatches: {len(mismatches)}\n")

    for m in mismatches[:10]:
        print(f"{m['Competidor']} | {m['Campo']}: {m['Original']} != {m['Gerado']}")

    print("\n=== FINAL RESULT ===")

    if not missing and not extra and not mismatches:
        print("✅ Rankings are CONSISTENT (ignoring order)")
    else:
        print("❌ Rankings are NOT consistent")

# Example
validate_ranking_ignore_order("ranking_original.csv", "ranking_generated.csv")