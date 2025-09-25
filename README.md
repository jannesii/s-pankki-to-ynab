# S-Pankki to YNAB

A small cross-platform utility that watches your downloads folder for S-Pankki account exports (`export.csv`), converts them to YNAB's CSV format, bulk uploads the transactions via the YNAB API, and archives both the converted and original files.

## Features
- Watches `~/Downloads/export.csv` (or `%UserProfile%\Downloads\export.csv` on Windows) for new exports
- Converts the S-Pankki CSV (semicolon separated, decimal comma) into YNAB-compatible columns
- Maps payees to categories based on your existing YNAB data
- Uploads transactions in bulk to minimise API calls
- Saves processed CSV files under `RESULTS/` and archives originals under `History/`

## Requirements
- Works on Windows 10/11 and Linux
- Python 3.9+
- Python packages: `pandas`, `requests`, `python-dotenv`
- YNAB Personal Access Token and the target budget ID

## Setup
1. Create and activate a virtual environment, then install dependencies:
   ```bash
   python -m venv .venv
   # Windows
   .\\.venv\\Scripts\\activate
   # Linux
   source .venv/bin/activate
   pip install pandas requests python-dotenv
   ```
2. Copy `.env.example` to `.env` and fill in your credentials:
   ```ini
   API_KEY="<your-ynab-personal-access-token>"
   BUDGET_ID="<your-budget-id>"
   ACCOUNT_ID="<your-ynab-account-id>"
   DEFAULT_CATEGORY_ID="<your-fallback-category-id>"
   ```

## Usage
1. Export transactions from S-Pankki as `export.csv` and leave the file in your downloads folder.
2. Start the watcher: `python main.py`.
3. When `export.csv` appears, the tool moves it into the project directory, converts the data, uploads the transactions to YNAB, and writes outputs to:
   - Processed CSV: `RESULTS/S-Bank_YNAB_<timestamp>.csv`
   - Original archive: `History/export_<timestamp>.csv`
4. Logs are written to `run.log` and echoed to the console.

## Project Layout
- `main.py`: Entry point that configures logging and starts the watcher
- `src/__init__.py`: Loads environment variables and bootstraps the app
- `src/config.py`: Builds runtime paths and watcher settings
- `src/sync_service.py`: Coordinates CSV processing and YNAB uploads
- `src/csv_processing.py`: Pandas transforms from the bank export to YNAB columns
- `src/ynab_client.py`: Minimal YNAB API client used for metadata and uploads
- `src/file_ops.py`: Helpers for safe file moves

## Configuration Notes
- Credentials are read from `.env` via `python-dotenv`; no JSON config files are required.
- `ACCOUNT_ID` selects the YNAB account for uploads and `DEFAULT_CATEGORY_ID` provides the fallback category mapping; set both in `.env`.
- The watcher defaults to `~/Downloads`. If your exports land elsewhere, adjust `downloads_dir` handling in `src/config.py`.

## Troubleshooting
- **Missing file**: Ensure the export is named `export.csv` and that the configured downloads folder exists.
- **API failures**: Double-check `API_KEY`, `BUDGET_ID`, `ACCOUNT_ID`, and `DEFAULT_CATEGORY_ID` values and review `run.log` for the API response.
- **Unexpected categories**: Confirm `DEFAULT_CATEGORY_ID` matches your desired fallback or adjust the logic in `src/sync_service.py`.

## License
No license specified. Add one before distributing the project.
