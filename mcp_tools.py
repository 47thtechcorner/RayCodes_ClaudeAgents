import pandas as pd
import os

MESSY_CSV_PATH = "messy_data.csv"
CLEANED_CSV_PATH = "cleaned_data.csv"

def initialize_cleaned_data():
    """Initializes cleaned_data.csv by copying messy_data.csv if it doesn't exist."""
    if not os.path.exists(CLEANED_CSV_PATH):
        if os.path.exists(MESSY_CSV_PATH):
            import shutil
            shutil.copy(MESSY_CSV_PATH, CLEANED_CSV_PATH)

def get_data_preview(**kwargs) -> str:
    """
    Loads the cleaned_data.csv file and returns a string summary/preview of the data.
    Use this to inspect the current state of the dataset.
    """
    initialize_cleaned_data()
    if not os.path.exists(CLEANED_CSV_PATH):
        return "Error: Data source not found."
    
    df = pd.read_csv(CLEANED_CSV_PATH)
    return df.to_string()

def update_cell(row_index: int, column_name: str, new_value: str, **kwargs) -> str:
    """
    Modifies a specific cell in the cleaned_data.csv file and saves the change.
    
    Args:
        row_index: The integer index of the row to update.
        column_name: The name of the column to update (e.g., 'name', 'city', 'join_date').
        new_value: The new string value to place in the cell.
        
    Returns:
        A success message indicating the update was performed.
    """
    initialize_cleaned_data()
    if not os.path.exists(CLEANED_CSV_PATH):
        return "Error: Data source not found."
    
    df = pd.read_csv(CLEANED_CSV_PATH)
    
    if row_index not in df.index:
        return f"Error: Row index {row_index} out of bounds."
    
    if column_name not in df.columns:
        return f"Error: Column '{column_name}' not found."
    
    old_value = df.at[row_index, column_name]
    df.at[row_index, column_name] = new_value
    df.to_csv(CLEANED_CSV_PATH, index=False)
    
    return f"Successfully updated row {row_index}, column '{column_name}' from '{old_value}' to '{new_value}'."

# Mapping for Ollama tool calling
available_functions = {
    "get_data_preview": get_data_preview,
    "update_cell": update_cell,
}

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_data_preview",
            "description": "Loads the cleaned_data.csv file and returns a string summary/preview of the data.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "update_cell",
            "description": "Modifies a specific cell in the cleaned_data.csv file and saves the change.",
            "parameters": {
                "type": "object",
                "properties": {
                    "row_index": {
                        "type": "integer",
                        "description": "The integer index of the row to update.",
                    },
                    "column_name": {
                        "type": "string",
                        "description": "The name of the column to update.",
                    },
                    "new_value": {
                        "type": "string",
                        "description": "The new string value to place in the cell.",
                    },
                },
                "required": ["row_index", "column_name", "new_value"],
            },
        },
    },
]
