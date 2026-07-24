import joblib
from sklearn.pipeline import Pipeline
from database.load_dataset import load_maintenance_dataset
from modules.maintenance.feature_engineering import (
    build_feature,
    create_target
)
from modules.common.model_training import (
    split_data,
    build_baseline_model,
    train_model,
    build_random_forest,
    build_xgboost,
    cross_validate_model
)

from modules.common.preprocessing import (
    drop_unused_columns,
    split_features_target,
    build_preprocessor
)
from modules.maintenance.evaluation import evaluate_model
from modules.maintenance.feature_importance import show_feature_importance
from modules.common.save_model import save_model
from common.model_tuning import (tune_classifier)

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

pipeline = Pipeline(
    steps=[
        (
            "preprocessor",
            preprocessor
        ),
        (
            "model",
            build_xgboost()
        )
    ]
)

pipeline = train_model(
    pipeline,
    X_train,
    y_train
)
cross_validate_model(
    model=pipeline,
    X_train=X_train,
    y_train=y_train,
)

best_model, best_params, best_score = tune_classifier(
    model=pipeline,
    X_train=X_train,
    y_train=y_train,
    param_distributions=param_grid,
)

evaluate_model(
    pipeline,
    X_test,
    y_test
)
feature_importance = show_feature_importance(
    pipeline,
    X_train,
)

# Save the model
save_model(pipeline)