import os
import pandas as pd

# Adjust these variables according to your specific details
downloads_path = 'C:\\Users\\tanzi\\Downloads'  # Windows path format
file1_name = 'CSV_1.csv'
file2_name = 'CSV_2.csv'
common_column_name = 'Course ID'

# Construct the full paths to the files
file1_path = os.path.join(downloads_path, file1_name)
file2_path = os.path.join(downloads_path, file2_name)

# Attempt to read the CSV files with UTF-16 encoding
try:
    file1_df = pd.read_csv(file1_path, encoding='utf-16')
    file2_df = pd.read_csv(file2_path, encoding='utf-16')
except UnicodeDecodeError as e:
    # If UTF-16 doesn't work, you may need to try another encoding, for example:
    # file1_df = pd.read_csv(file1_path, encoding='ISO-8859-1')
    # file2_df = pd.read_csv(file2_path, encoding='ISO-8859-1')
    print(f"Error reading files with UTF-16 encoding: {e}")
    print("You might need to try a different encoding.")
else:
    # Merge the dataframes on the common column
    merged_df = pd.merge(file1_df, file2_df, on=common_column_name, how='inner')

    # Specify the name of the output file
    output_file_name = 'merged_file.csv'
    output_file_path = os.path.join(downloads_path, output_file_name)

    # Save the merged dataframe to a new CSV file in the downloads directory
    merged_df.to_csv(output_file_path, index=False)

    print(f'Merged file saved to {output_file_path}')
