"""Convert ImmuneApp supplementary xlsx files to parquet in brick/."""
import pathlib
import pandas as pd

DOWNLOAD = pathlib.Path("download")
BRICK = pathlib.Path("brick")
BRICK.mkdir(exist_ok=True)


def save_parquet(df: pd.DataFrame, name: str):
    # Coerce mixed-type object columns to string to avoid ArrowTypeError
    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].astype(str)
    out = BRICK / f"{name}.parquet"
    df.to_parquet(out, index=False)
    print(f"  Wrote {out}: {len(df):,} rows x {len(df.columns)} cols")
    print(f"  Columns: {list(df.columns)}")
    print(f"  Sample:\n{df.head(2).to_string()}")
    return df


# --- Supplementary 1: Monoallelic EL training ---
print("\n=== Supp1: EL monoallelic training ===")
df1 = pd.read_excel(DOWNLOAD / "supp1_el_monoallelic_train.xlsx", engine="openpyxl")
df1.columns = [c.strip() for c in df1.columns]
save_parquet(df1, "el_monoallelic_train")

# --- Supplementary 2: Monoallelic EL test ---
print("\n=== Supp2: EL monoallelic test ===")
df2 = pd.read_excel(DOWNLOAD / "supp2_el_monoallelic_test.xlsx", engine="openpyxl")
df2.columns = [c.strip() for c in df2.columns]
save_parquet(df2, "el_monoallelic_test")

# --- Supplementary 3: Multiallelic EL benchmark ---
print("\n=== Supp3: EL multiallelic benchmark ===")
df3 = pd.read_excel(DOWNLOAD / "supp3_el_multiallelic_benchmark.xlsx", engine="openpyxl")
df3.columns = [c.strip() for c in df3.columns]
save_parquet(df3, "el_multiallelic_benchmark")

# --- Supplementary 4: Multiallelic EL training ---
print("\n=== Supp4: EL multiallelic training ===")
df4 = pd.read_excel(DOWNLOAD / "supp4_el_multiallelic_train.xlsx", engine="openpyxl")
df4.columns = [c.strip() for c in df4.columns]
save_parquet(df4, "el_multiallelic_train")

# --- Supplementary 5: ImmuneApp-MA merged training ---
print("\n=== Supp5: ImmuneApp-MA merged training ===")
df5 = pd.read_excel(DOWNLOAD / "supp5_immuneapp_ma_merged_train.xlsx", engine="openpyxl")
df5.columns = [c.strip() for c in df5.columns]
save_parquet(df5, "immuneapp_ma_merged_train")

# --- Supplementary 6: Immunogenicity (neoepitopes) ---
print("\n=== Supp6: Immunogenicity dataset ===")
df6 = pd.read_excel(DOWNLOAD / "supp6_immunogenicity.xlsx", engine="openpyxl")
df6.columns = [c.strip() for c in df6.columns]
save_parquet(df6, "immunogenicity")

# --- Supplementary 7: Binding affinity ---
print("\n=== Supp7: Binding affinity ===")
df7 = pd.read_excel(DOWNLOAD / "supp7_binding_affinity.xlsx", engine="openpyxl")
df7.columns = [c.strip() for c in df7.columns]
save_parquet(df7, "binding_affinity")

print("\nAll parquet files written to brick/")
