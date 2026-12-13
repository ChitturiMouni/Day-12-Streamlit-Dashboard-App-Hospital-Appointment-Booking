# Design notes

- Streamlit was selected for rapid delivery of an interactive data dashboard with minimal frontend code.
- Pandas performs CSV loading, validation, filtering, and aggregation.
- A local CSV keeps the example easy to run; it is not suitable for concurrent production workloads or large-scale data.
- The app caches data loading for responsiveness. Refresh/reload behavior should be designed carefully when the underlying dataset changes.
- Revenue is an illustrative metric derived from completed appointment fees, not verified cash collection.
