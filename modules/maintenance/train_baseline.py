"""Fast, interview-ready baseline experiment for maintenance prediction."""

import pandas as pd
from sklearn.pipeline import Pipeline
from database.load_dataset import load_maintenance_dataset
from modules.maintenance.feature_engineering import build_feature, create_target
from modules.common.model_training import temporal_split_data, build_baseline_model, build_random_forest, build_xgboost
from modules.common.preprocessing import drop_unused_columns, split_features_target, build_preprocessor
from modules.maintenance.evaluation import evaluate_model


def run():
    df = create_target(build_feature(load_maintenance_dataset()))
    train, validation, test = temporal_split_data(df)

    print(f"Train:      {train['snapshot_date'].min().date()} -> {train['snapshot_date'].max().date()} ({len(train):,} rows)")
    print(f"Validation: {validation['snapshot_date'].min().date()} -> {validation['snapshot_date'].max().date()} ({len(validation):,} rows)")
    print(f"Test:       {test['snapshot_date'].min().date()} -> {test['snapshot_date'].max().date()} ({len(test):,} rows)")
    print(f"Train target rate: {train['maintenance_required_next_90d'].mean():.3f}")
    print(f"Validation target rate: {validation['maintenance_required_next_90d'].mean():.3f}")
    print(f"Test target rate: {test['maintenance_required_next_90d'].mean():.3f}\n")

    target = "maintenance_required_next_90d"
    train_model_df = drop_unused_columns(train)
    validation_model_df = drop_unused_columns(validation)
    test_model_df = drop_unused_columns(test)

    X_train, y_train = split_features_target(train_model_df)
    X_val, y_val = split_features_target(validation_model_df)
    X_test, y_test = split_features_target(test_model_df)

    preprocessor = build_preprocessor()
    candidates = {
        "LogisticRegression": build_baseline_model(),
        "RandomForest": build_random_forest(),
        "XGBoost": build_xgboost(),
    }

    results = []
    for name, estimator in candidates.items():
        pipeline = Pipeline([("preprocessor", preprocessor), ("model", estimator)])
        pipeline.fit(X_train, y_train)
        val_results = evaluate_model(pipeline, X_val, y_val)
        results.append({"model": name, "split": "validation", **val_results})
        test_results = evaluate_model(pipeline, X_test, y_test)
        results.append({"model": name, "split": "test", **test_results})

    print("\nSUMMARY")
    print(pd.DataFrame(results).to_string(index=False))


if __name__ == "__main__":
    run()
