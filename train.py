from src.data_access.load_dataset import load_maintenance_dataset
from src.feature_engineering import (
    build_feature,
    create_target
)

df = load_maintenance_dataset()
df = build_feature(df)
df = create_target(df)

print(df.head())
print(df["maintenance_required"].value_counts())