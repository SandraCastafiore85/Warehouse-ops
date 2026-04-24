import pandas as pd
from docx import Document

#from source csv, extract a list of product IDs and store in a dataframe, ensuring product_id is treated as a string to preserve leading zeros.
def load_products(file_path):
    df = pd.read_csv(file_path)
    df["product_id"] = df["product_id"].astype(str)
    return df

#from source document, extract descriptions and associate them with product IDs, returning a dictionary mapping product_id to description.
def extract_all_descriptions(doc_path):
    doc = Document(doc_path)
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    
    descriptions = {}
    current_id = None
    current_desc = []

    for line in paragraphs:
        # Assume any standalone line could be an ID
        if current_id is None:
            current_id = line
            current_desc = []
        elif line.isupper() or line.isdigit():  # crude ID detection, check and see if this works!
            descriptions[current_id] = " ".join(current_desc)
            current_id = line
            current_desc = []
        else:
            current_desc.append(line)

    if current_id:
        descriptions[current_id] = " ".join(current_desc)
    
    #for any product_id that doesn't have a description, either set it to None or an empty string. For this use case, set it to None, to identify missing descriptions.
    for pid in descriptions:
        if not descriptions[pid]:
            descriptions[pid] = None
    #check for missing descriptions and log a warning (helpful for debugging)
    missing_desc = sum(1 for desc in descriptions.values() if desc is None)
    if missing_desc > 0:
        print(f"Warning: {missing_desc} product IDs found without descriptions")
    return descriptions

#alternate option: if the dataset gets too large, we can filter descriptions during extraction to only keep those matching our target product IDs, reducing memory usage. For our use case, it's not worth it, as we only expect to be processing a few dozen records at a time.
#The previous option, which we went with, allows us to maintain separation of concerns.
# def extract_descriptions(doc_path, target_ids):
#     doc = Document(doc_path)
#     paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    
#     descriptions = {}
#     current_id = None
#     current_desc = []

#     for line in paragraphs:
#         if line in target_ids:
#             if current_id:
#                 descriptions[current_id] = " ".join(current_desc)
#             current_id = line
#             current_desc = []
#         else:
#             current_desc.append(line)

#     if current_id:
#         descriptions[current_id] = " ".join(current_desc)

#     return descriptions