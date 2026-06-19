"""Download ImmuneApp supplementary datasets from Springer (Nature Communications 2024)."""
import pathlib, requests, time

DOWNLOAD_DIR = pathlib.Path("download")
DOWNLOAD_DIR.mkdir(exist_ok=True)

# Supplementary data files from Springer static content
# Article doi 10.1038/s41467-024-53296-0
BASE_URL = "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-024-53296-0/MediaObjects"
# MOESM3..MOESM9 correspond to supplementary files 1..7
FILES = {
    "supp1_el_monoallelic_train.xlsx": "41467_2024_53296_MOESM3_ESM.xlsx",
    "supp2_el_monoallelic_test.xlsx": "41467_2024_53296_MOESM4_ESM.xlsx",
    "supp3_el_multiallelic_benchmark.xlsx": "41467_2024_53296_MOESM5_ESM.xlsx",
    "supp4_el_multiallelic_train.xlsx": "41467_2024_53296_MOESM6_ESM.xlsx",
    "supp5_immuneapp_ma_merged_train.xlsx": "41467_2024_53296_MOESM7_ESM.xlsx",
    "supp6_immunogenicity.xlsx": "41467_2024_53296_MOESM8_ESM.xlsx",
    "supp7_binding_affinity.xlsx": "41467_2024_53296_MOESM9_ESM.xlsx",
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; BioBricks/1.0; +https://biobricks.ai)"
}

for local_name, remote_name in FILES.items():
    dest = DOWNLOAD_DIR / local_name
    if dest.exists() and dest.stat().st_size > 100_000:
        print(f"Already exists: {dest} ({dest.stat().st_size:,} bytes)")
        continue
    url = f"{BASE_URL}/{remote_name}"
    print(f"Downloading {url} -> {dest}")
    r = requests.get(url, headers=HEADERS, timeout=300, stream=True)
    r.raise_for_status()
    with open(dest, "wb") as f:
        for chunk in r.iter_content(chunk_size=1024 * 1024):
            f.write(chunk)
    print(f"  Saved {dest.stat().st_size:,} bytes")
    time.sleep(1)

print("All downloads complete.")
