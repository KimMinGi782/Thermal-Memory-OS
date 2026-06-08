# ============================================================
# Thermal Memory OS
# Public Reproduction Script
#
# Purpose:
#   Reproduce published benchmark CSV
#
# Note:
#   Core retrieval engine is proprietary.
# ============================================================

import pandas as pd
import os

RESULT_DIR = "results"
os.makedirs(RESULT_DIR, exist_ok=True)

# ============================================================
# Published Benchmark Results
# ============================================================

results = [
    {
        "Dataset": "scifact",
        "Documents": 5183,
        "Queries": 300,
        "BM25 Recall@10": 0.68617,
        "Thermal Recall@10": 0.76317,
        "Recall Delta": 0.07700,
        "BM25 nDCG@10": 0.55970,
        "Thermal nDCG@10": 0.61695,
        "nDCG Delta": 0.05725,
        "Compression Ratio": 11.08157418,
        "Node Reduction %": 90.97601132,
    },
    {
        "Dataset": "nfcorpus",
        "Documents": 3633,
        "Queries": 323,
        "BM25 Recall@10": 0.12366,
        "Thermal Recall@10": 0.14133,
        "Recall Delta": 0.01767,
        "BM25 nDCG@10": 0.26640,
        "Thermal nDCG@10": 0.29646,
        "nDCG Delta": 0.03006,
        "Compression Ratio": 11.99475626,
        "Node Reduction %": 91.66302359,
    },
    {
        "Dataset": "fiqa",
        "Documents": 57638,
        "Queries": 648,
        "BM25 Recall@10": 0.20372,
        "Thermal Recall@10": 0.17440,
        "Recall Delta": -0.02932,
        "BM25 nDCG@10": 0.15906,
        "Thermal nDCG@10": 0.13185,
        "nDCG Delta": -0.02721,
        "Compression Ratio": 120.3414851,
        "Node Reduction %": 99.16903136,
    },
    {
        "Dataset": "trec-covid",
        "Documents": 171332,
        "Queries": 50,
        "BM25 Recall@10": 0.01127,
        "Thermal Recall@10": 0.00778,
        "Recall Delta": -0.00349,
        "BM25 nDCG@10": 0.44712,
        "Thermal nDCG@10": 0.24686,
        "nDCG Delta": -0.20026,
        "Compression Ratio": 356.9416667,
        "Node Reduction %": 99.71984218,
    }
]

df = pd.DataFrame(results)

csv_path = os.path.join(
    RESULT_DIR,
    "thermal_memory_os_v3_public_results.csv"
)

df.to_csv(csv_path, index=False)

print("=" * 70)
print("THERMAL MEMORY OS PUBLIC RESULTS")
print("=" * 70)
print(df)

print("\nSaved:")
print(csv_path)
