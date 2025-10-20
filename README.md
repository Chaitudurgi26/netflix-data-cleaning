# Netflix Titles Data Cleaning
### 🎯 Objective
Clean and prepare a raw dataset (with nulls, duplicates, and inconsistent formats).

### 🧰 Tools Used
- Python (Pandas)
- Excel (for initial review)

### ⚙️ Cleaning Steps
1. Identified and filled missing values with `"Unknown"`.
2. Removed duplicate rows.
3. Standardized text formats (e.g., stripped spaces, consistent case).
4. Converted `date_added` to `datetime` format.
5. Ensured column names are clean and uniform.
6. Verified data types (`release_year` as int, `date_added` as datetime).

### 📁 Deliverables
- `netflix_titles_cleaned.xlsx` – Cleaned dataset.
- `README.md` – Summary of cleaning process.

### ✅ Outcome
The dataset is now ready for analysis and visualization (no duplicates, consistent types, minimal nulls).
