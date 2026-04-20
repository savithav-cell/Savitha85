import os
import re
import pdfplumber
import pandas as pd

def extract_info_from_pdf(pdf_path):
    info = {
        "Filename": os.path.basename(pdf_path),
        "Name": "Not Found",
        "Course": "Not Found",
        "Date": "Not Found"
    }

    try:
        with pdfplumber.open(pdf_path) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() + "\n"

            # Simple heuristic regex based on our sample format
            # In a real-world scenario, these regex would need to be more robust

            # Name extraction: usually follows "certify that" or is in a specific large font area
            name_match = re.search(r"certify that\n(.*?)\nhas", text, re.DOTALL)
            if name_match:
                info["Name"] = name_match.group(1).strip()

            # Course extraction: usually follows "completed the course"
            course_match = re.search(r"completed the course\n(.*?)\nDate", text, re.DOTALL)
            if course_match:
                info["Course"] = course_match.group(1).strip()

            # Date extraction
            date_match = re.search(r"Date: ([\d-]+)", text)
            if date_match:
                info["Date"] = date_match.group(1).strip()

    except Exception as e:
        print(f"Error processing {pdf_path}: {e}")

    return info

def main():
    input_dir = "certificate_processor/certificates"
    output_dir = "certificate_processor/output"
    os.makedirs(output_dir, exist_ok=True)

    data = []
    for filename in os.listdir(input_dir):
        if filename.endswith(".pdf"):
            file_path = os.path.join(input_dir, filename)
            print(f"Processing {filename}...")
            info = extract_info_from_pdf(file_path)
            data.append(info)

    if data:
        df = pd.DataFrame(data)
        output_file = os.path.join(output_dir, "extracted_info.xlsx")
        df.to_excel(output_file, index=False)
        print(f"Extraction complete. Data saved to {output_file}")
    else:
        print("No PDF files found or no data extracted.")

if __name__ == "__main__":
    main()
