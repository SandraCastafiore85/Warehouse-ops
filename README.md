
# Product ETL Pipeline


## Overview
# Extract
This project extracts product data from:
- a CSV file (structured data)
- Word document (unstructured descriptions)

# Transform
The next step is filtering for the specific products that have been selected for sale on the third party website.




## Tech Stack
- Python
- pandas
- python-docx

## How to Run
```bash
python src/main.py
# Product Data ETL Pipeline

## Overview
# Problem Statement
A wholesaler wants to sell their products via a third party online marketplace.
Listing information can be uploaded via a specially-formatted csv.
To create the listings for the product, data must be consolidated from a couple of different sources: the wholesaler's internal product database, and marketing copy compiled in a separate word document.
The data also must be properly organised: the fields in the wholesaler's database must be appropriately mapped to the fields in the third party's csv.

# Technical Solution
This project implements a modular, configuration-driven ETL (Extract, Transform, Load) pipeline that consolidates product data from multiple sources into a clean, structured output file.

The pipeline ingests:

* Structured product data from a CSV file
* Unstructured product descriptions from a Word document

It then:

* Filters a subset of products
* Enriches records with descriptions
* Applies a schema to define the final dataset (including renaming, ordering, and default values)
* Outputs a clean CSV file according to third party specs

---

##  Project Structure

```
product_etl/
├── src/
│   ├── extract.py      # Data ingestion logic
│   ├── transform.py    # Filtering, enrichment, schema application
│   ├── load.py         # Output writing logic
│   └── main.py         # Pipeline orchestration
├── config/
│   └── config.yaml     # Pipeline configuration
├── data/
│   ├── raw/            # Input files (CSV, DOCX)
│   └── processed/      # Output files (generated)
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Breakdown

### 1. Extract

* Loads product data from a CSV file into a pandas DataFrame
* Parses a Word document to extract product descriptions

### 2. Transform

* Filters products based on a list of target product IDs
* Joins product data with descriptions
* Applies a schema to:

  * Rename fields
  * Enforce column order
  * Fill missing values with defaults
  * Add new fields not present in the source data

### 3. Load

* Writes the final dataset to a CSV file at a configured location

---

## Features

### Configuration

All inputs, outputs, and schema definitions are controlled via `config.yaml`.

### Schema-based transformation

The output structure is explicitly defined, including:

* Field names
* Source mappings
* Default values
* Column order

### Unstructured data handling

Extracts and maps descriptions from a Word document into structured output.

### Separation of concerns

Clear separation of:

* extraction
* transformation
* loading

---

## How to Run

### 1. Set up environment

```bash
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

### 2. Run the pipeline

```bash
python src/main.py
```

### 3. Output

The final dataset will be written to:

```
data/processed/output.csv
```

---

## Notes

* The Word document must follow a consistent format (product ID followed by description)
* Output folders must exist or will be created automatically
* Missing descriptions and fields are handled via schema defaults

---

## 🔮 Future Improvements

* Add logging and error handling
* Support CLI arguments for dynamic config selection
* Validate schema against input data
* Add support for derived fields (e.g. calculated columns)
* Extend to database output (e.g. SQLite or Postgres)
* Introduce data quality reporting

---

## Design Philosophy

This project emphasizes:

* Separation of concerns
* Config-driven pipelines
* Schema enforcement
* Reproducibility

It is designed to reflect real-world data engineering patterns while remaining lightweight and easy to understand.

---

## 📚 Tech Stack

* Python
* pandas
* python-docx
* PyYAML

---

## 👤 Author

Built as a portfolio project to demonstrate ETL pipeline design, schema-driven transformations, and handling of semi-structured data.
