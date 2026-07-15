from sklearn.pipeline import Pipeline
from src.data_access.load_dataset import load_maintenance_dataset
from src.feature_engineering import (
    build_feature,
    create_target
)
from src.model_training import (
    split_data,
    build_baseline_model,
    train_model
)

from src.preprocessing import (
    drop_unused_columns,
    split_features_target,
    build_preprocessor
)

df = load_maintenance_dataset()
df = build_feature(df)
df = create_target(df)

df = drop_unused_columns(df)

X, y = split_features_target(df)

preprocessor = build_preprocessor()

X_train, X_test, y_train, y_test = split_data(
    X,
    y
)
print(X_train.dtypes)
print(X_train.head())
print(X_train.select_dtypes(include="object").columns)

pipeline = Pipeline(
    steps=[
        (
            "preprocessor",
            preprocessor
        ),
        (
            "model",
            build_baseline_model()
        )
    ]
)

pipeline = train_model(
    pipeline,
    X_train,
    y_train
)

print(df.head())
print(df["maintenance_required"].value_counts())