# Task 02: Reusable Data Cleaning Module

import numpy as np
import pandas as pd


def clean_student_data(data):
    """Clean missing values, duplicates, and invalid student records."""

    cleaned = data.copy()

    # Remove duplicate records
    cleaned = cleaned.drop_duplicates()

    # Fill missing numerical values with median
    for col in cleaned.select_dtypes(include=np.number).columns:
        cleaned[col] = cleaned[col].fillna(cleaned[col].median())

    # Correct invalid age values
    cleaned.loc[cleaned["age"] > 22, "age"] = cleaned["age"].median()

    # Correct invalid grade values
    for col in ["G1", "G2", "G3"]:
        cleaned.loc[
            (cleaned[col] < 0) | (cleaned[col] > 20), col
        ] = cleaned[col].median()

    return cleaned