
import sys
import pandas as pd

input_file = sys.argv[1]
output_file = sys.argv[2]

df = pd.read_csv(input_file)

df.drop_duplicates(inplace=True)

# Handle missing values
for col in df.columns:
    if df[col].dtype in ['float64', 'int64']:
        df[col].fillna(df[col].median(), inplace=True)
    else:
        df[col].fillna('Unknown', inplace=True)

# Clean text
df = df.applymap(lambda x: x.strip().lower() if isinstance(x, str) else x)

df.to_csv(output_file, index=False)

print("Cleaning completed successfully.")
