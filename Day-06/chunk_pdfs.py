import glob
import os
import pymupdf
from langchain_text_splitters import RecursiveCharacterTextSplitter

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    separators=["\n\n", "\n", ". ", " ", ""],
)

pdf_files = sorted(glob.glob("*.pdf"))
all_chunks = []

for pdf_path in pdf_files:
    filename = os.path.basename(pdf_path)
    doc = pymupdf.open(pdf_path)
    total_pages = len(doc)
    file_chunks = []

    for page_index in range(total_pages):
        page_text = doc[page_index].get_text("text").strip()
        if not page_text:
            continue

        page_chunks = splitter.split_text(page_text)
        for chunk_text in page_chunks:
            chunk_item = {
                "text": chunk_text,
                "metadata": {
                    "filename": filename,
                    "page_number": page_index + 1,
                },
            }
            file_chunks.append(chunk_item)
            all_chunks.append(chunk_item)

    doc.close()

    avg_length = (
        sum(len(c["text"]) for c in file_chunks) / len(file_chunks)
        if file_chunks
        else 0
    )

    print(f"=== {filename} ===")
    print(f"Total pages: {total_pages}")
    print(f"Total chunks: {len(file_chunks)}")
    print(f"Average chunk length: {avg_length:.1f} chars\n")

print("=== Sample Chunks Preview ===")
for i, item in enumerate(all_chunks[:3], start=1):
    print(f"Sample {i} | Metadata: {item['metadata']} | Length: {len(item['text'])}")
    print(item["text"])
    print("-" * 50)