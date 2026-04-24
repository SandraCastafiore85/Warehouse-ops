def save_to_csv(df, output_path):
    df.to_csv(output_path, index=False)

def map_columns(df, column_mapping):
    return df.rename(columns=column_mapping)