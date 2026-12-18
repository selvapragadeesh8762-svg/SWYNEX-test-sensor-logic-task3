import pandas as pd

REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]

def validate_file(input_path="practice-data.csv", output_path="sensor_test_results.csv"):
    try:
        data = pd.read_csv(input_path)
    except pd.errors.EmptyDataError:
        print("MISSING_INPUT: input file is empty; 0 records processed.")
        return

    missing_columns = [c for c in REQUIRED if c not in data.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    result = data.copy()
    result["missing_fields"] = result[REQUIRED].apply(
        lambda row: ", ".join(
            c for c, value in row.items()
            if pd.isna(value) or (isinstance(value, str) and not value.strip())
        ), axis=1
    )
    result["threshold_exceeded"] = (
        result["value"].notna() & result["threshold"].notna()
        & (result["value"] > result["threshold"])
    )
    result["validation_result"] = result.apply(
        lambda row: "MISSING_REQUIRED_DATA" if row["missing_fields"]
        else ("OUT_OF_RANGE" if row["threshold_exceeded"] else "NORMAL"),
        axis=1
    )
    result.to_csv(output_path, index=False)
    print(f"Records processed: {len(result)}")
    print(result["validation_result"].value_counts(dropna=False).to_string())
    print(f"Saved: {output_path}")

if __name__ == "__main__":
    validate_file()
