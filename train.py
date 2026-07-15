from src.data_access.load_dataset import load_maintenance_dataset
from src.feature_engineering import (
    build_feature,
    create_target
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

print(df.head())
print(df["maintenance_required"].value_counts())