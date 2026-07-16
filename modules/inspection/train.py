from modules.inspection.dataset import load_inspection_dataset
from modules.maintenance.feature_engineering import (
    build_feature,
    create_inspection_target,
)
from modules.common.preprocessing import (
    drop_unused_columns,
    split_features_target,
    build_preprocessor,
)
from modules.common.model_training import (
    split_regression_data,
    train_model,
)
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from modules.inspection.evaluation import (
    evaluate_regression_model,
)

from modules.inspection.feature_importance import show_feature_importance
from modules.common.save_model import save_model

df = load_inspection_dataset()

df = build_feature(df)

df = create_inspection_target(df)

df = drop_unused_columns(df)

X = df.drop(columns=["inspection_priority_score"])
y = df["inspection_priority_score"]

preprocessor = build_preprocessor()

X_train, X_test, y_train, y_test = split_regression_data(X, y)

pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "model",
            RandomForestRegressor(
                n_estimators=100,
                random_state=42,
            ),
        ),
    ]
)

pipeline = train_model(
    pipeline,
    X_train,
    y_train,
)

evaluate_regression_model(
    pipeline,
    X_test,
    y_test,
)

show_feature_importance(
    pipeline,
)

# Save model
save_model(
    pipeline,
    "inspection_model.pkl"
)