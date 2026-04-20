# Certificate Information Extractor

This project extracts information (Name, Course, Date) from PDF certificates and stores it in an Excel file.

## Project Structure

- `certificates/`: Directory containing the input PDF certificates.
- `output/`: Directory where the resulting Excel file is saved.
- `main.py`: The main script to run the extraction.

## Dependencies

The following Python libraries are required:
- `pandas`
- `openpyxl`
- `pdfplumber`

You can install them using:
```bash
pip install pandas openpyxl pdfplumber
```

## Usage

1. Place your PDF certificates in the `certificates/` directory.
2. Run the extraction script:
   ```bash
   python3 main.py
   ```
3. The extracted information will be saved in `output/extracted_info.xlsx`.

## Note on Extraction Logic

The script uses regular expressions to find information in the PDF text. If your certificates have a significantly different layout, you may need to adjust the regex patterns in `main.py`.
