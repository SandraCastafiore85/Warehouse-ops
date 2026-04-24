from extract import load_products, extract_all_descriptions
from transform import filter_products, attach_descriptions
from load import save_to_csv, map_columns
import yaml

# CONFIG SETUP
with open("config/config.yaml", "r") as f:
    config = yaml.safe_load(f)

PRODUCT_FILE = config["input"]["product_file"]
WORD_FILE = config["input"]["description_file"]
OUTPUT_FILE = config["output"]["file"]
schema = config["schema"]
TARGET_PRODUCT_IDs = config["target_product_ids"] 



def main():
    df = load_products(PRODUCT_FILE)
    df_filtered = filter_products(df, TARGET_PRODUCT_IDs)

    descriptions = extract_all_descriptions(WORD_FILE)

    df_with_desc = attach_descriptions(df_filtered, descriptions)

    # applying mapping here:
    df_final = map_columns(df_with_desc, column_mapping)

    save_to_csv(df_final, OUTPUT_FILE)

    print("Pipeline complete.")


if __name__ == "__main__":
    main()






