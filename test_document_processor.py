
from utils.document_processor import (
    extract_document_text,
    extract_pan_details
)

file_path = "data/documents/sample_pan.txt"

result = extract_document_text(file_path)

print("\nDOCUMENT EXTRACTION TEST")
print("-" * 45)

if result["success"]:

    print("Status: SUCCESS")
    print("File:", result["file_name"])

    extracted_text = result["extracted_text"]

    print("\nSTRUCTURED PAN DETAILS")
    print("-" * 45)

    pan_details = extract_pan_details(extracted_text)

    for key, value in pan_details.items():
        print(f"{key}: {value}")

else:
    print("Status: FAILED")
    print("Error:", result["error"])
