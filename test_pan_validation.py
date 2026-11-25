
from utils.document_processor import (
    extract_document_text,
    extract_pan_details
)

file_path = "data/documents/pan/sample_pan.txt"

# Read the PAN document
document = extract_document_text(file_path)

print("\nEXTRACTED DOCUMENT TEXT")
print("=" * 50)
print(document)

if document["success"]:

    # Extract PAN fields
    pan_details = extract_pan_details(
        document["extracted_text"]
    )

    print("\nEXTRACTED PAN DETAILS")
    print("=" * 50)

    for key, value in pan_details.items():
        print(f"{key}: {value}")