# Prepare data for ML algorithms. Raw Data → Clean Data
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import make_column_selector

def drop_unused_columns(df:pd.DataFrame)-> pd.DataFrame:
    """
    Remove columns not useful for model training.
    """
    df = df.copy()
    
    columns_to_drop = [
        "building_id",
        "building_code",
        "construction_year"
    ]
    
    return df.drop(columns=columns_to_drop)

def split_features_target(df:pd.DataFrame):
    X = df.drop(columns=["maintenance_required"])
    y = df["maintenance_required"]

    return X, y

def build_preprocessor():
    categorical_selector = make_column_selector(dtype_include=object)
    numerical_selector = make_column_selector(dtype_exclude=object)
    categorical_pipeline = Pipeline(
        steps=[
          (  
            "imputer",
            SimpleImputer(strategy="most_frequent")
          ),
          (
              "encoder",
              OneHotEncoder(handle_unknown="ignore")
          )
        ]
    )
    numerical_pipeline = Pipeline(
        steps=[
            (
                "imputer",
                SimpleImputer(strategy="median")
            )
        ]
    )
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                categorical_pipeline,
                categorical_selector
            ),
            (
                "numerical",
                numerical_pipeline,
                numerical_selector
            )
        ]
    )
    return preprocessor