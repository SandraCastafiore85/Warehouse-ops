#filter the products dataframe to only include rows where product_id is in the target_ids list, returning the filtered dataframe.
def filter_products(df, target_ids):
    #check that each target_id is in the dataframe, else return a list of target_ids that are missing
    missing_ids = [tid for tid in target_ids if tid not in df["product_id"].values]
    if missing_ids:
        print(f"Warning: The following target product IDs were not found in the dataset: {missing_ids}")
    return df[df["product_id"].isin(target_ids)]

#attach descriptions to the filtered products dataframe by mapping product_id to description using the provided description_map dictionary, returning a new dataframe with an added 'description' column.
def attach_descriptions(df, description_map):
    df = df.copy()
    df["description"] = df["product_id"].map(description_map)
    #optional: check for any products that didn't get a description and log a warning
    missing = df["description"].isna().sum()
    if missing > 0:
        print(f"Warning: {missing} products missing descriptions")
    return df

#build the output dataframe based on the provided schema, which defines the desired output structure and any necessary transformations or default values. This allows us to maintain a clear separation between the data processing logic and the output formatting, making it easier to adapt to changes in the output requirements without needing to modify the core transformation code.
def build_output(df, schema):
    output = {}

    for field in schema:
        name = field["name"]
        source = field.get("source")
        default = field.get("default")

        if source and source in df.columns:
            col = df[source].copy()
            col = col.fillna(default) if default is not None else col
        else:
            col = default

        output[name] = col

    return pd.DataFrame(output)