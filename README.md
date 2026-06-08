# Thermal-Memory-OS
Official implementation of "Thermal Memory OS: Sparse Activation Retrieval Through Dynamic Thermal Routing". Contains source code, configuration scripts, and BEIR benchmark results.
## ⚡ Key Features

* **Sparse Activation Retrieval:** Replaces exhaustive scanning by triggering only contextually awakened document clusters.
* **Dynamic Thermal Routing:** Forms an optimized, adaptive context corridor based on initial relevance estimation signals.
* **Predictive Rescue Routing:** Prevents systemic omission risks by dynamically retrieving secondary candidates outside the primary corridor.
* **Noise Suppression & Cut-off:** Dynamically filters out weakly activated nodes to optimize the final ranking layer.
* **Retrieval Compression:** Minimizes memory footprint and cloud infrastructure overhead (OPEX) by up to several hundred folds on large-scale datasets.

---

## 🛠️ System Architecture

The retrieval pipeline operates sequentially through four main control stages:

1. **Memory Awakening:** An initial low-cost layer estimates semantic coordinates and targets memory regions.
2. **Corridor Formation:** High-activation candidate elements are grouped to form the primary retrieval corridor.
3. **Rescue Routing:** Mitigates false-negative risks by adding cross-boundary boundary candidates.
4. **Noise Suppression:** Erases under-threshold interference nodes before final scoring.
5. **Final Ranking:** Standard BM25 execution is localized exclusively inside the verified active corridor.

---

## 📊 Benchmark Results

Evaluated against the industry-standard **BEIR Benchmark suite (SciFact dataset)** using full-search BM25 as the baseline.

### Retrieval Performance & Quality

| Method | Recall@10 | nDCG@10 | Active Nodes |
| :--- | :---: | :---: | :---: |
| **BM25 (Full Search)** | 0.6862 | 0.5597 | 5,183 (100%) |
| **Thermal Memory OS** | **0.7632** | **0.6169** | **467.7 (9.02%)** |
| *Delta* | *+0.0770 (+11.2%)* | *+0.0573 (+10.2%)* | *-90.98%* |

### Efficiency Metrics

* **Active Node Reduction:** **90.98%** (Only ~9% of the corpus participated in ranking)
* **Search Space Compression Ratio:** **11.08×**
* **Scalability Insight:** In larger-scale BEIR environments (e.g., FiQA, TREC-COVID), the architecture scales adaptively, achieving up to **356.94× compression ratios** and **99.72% node reduction** under strict budget allocation.

---

## 🔬 Limitations & Future Work

The current research prototype utilizes a global coordinate lookup array for memory awakening, which encounters scalability barriers (Out-of-Memory) on multi-million scale collections (e.g., DBPedia-Entity 4.6M). 

Future expansion lines include:
* **Hierarchical Memory Routing** to distribute large index blocks.
* **Streaming Retrieval & Chunked Activation** profiles.
* **Adaptive Activation Budgeting** to maintain high nDCG consistency across ultra-large datasets.

---

## 📜 Repository Structure

```text
├── src/                    # Core retrieval and routing engine
├── scripts/                # Evaluation & benchmark execution notebooks
├── results/                # Raw CSV performance outputs
├── LICENSE                 # MIT License
└── README.md               # Project documentation
