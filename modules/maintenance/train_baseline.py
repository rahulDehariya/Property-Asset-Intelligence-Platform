"""MLflow experiment tracking for maintenance prediction."""

import mlflow
import mlflow.sklearn
import pandas as pd

from sklearn.pipeline import Pipeline

from database.load_dataset import load_maintenance_dataset
from modules.maintenance.feature_engineering import (
    build_feature,
    create_target,
)
from modules.common.model_training import (
    temporal_split_data,
    build_baseline_model,
    build_random_forest,
    build_xgboost,
)
from modules.common.preprocessing import (
    drop_unused_columns,
    split_features_target,
    build_preprocessor,
)
from modules.maintenance.evaluation import evaluate_model


def run():

    # ---------------------------------------------------------
    # 1. Load and prepare dataset
    # ---------------------------------------------------------
    df = create_target(
        build_feature(
            load_maintenance_dataset()
        )
    )

    train, validation, test = temporal_split_data(df)

    print(
        f"Train:      {train['snapshot_date'].min()} "
        f"-> {train['snapshot_date'].max()} "
        f"({len(train):,} rows)"
    )

    print(
        f"Validation: {validation['snapshot_date'].min()} "
        f"-> {validation['snapshot_date'].max()} "
        f"({len(validation):,} rows)"
    )

    print(
        f"Test:       {test['snapshot_date'].min()} "
        f"-> {test['snapshot_date'].max()} "
        f"({len(test):,} rows)"
    )

    print(
        f"Train target rate: "
        f"{train['maintenance_required'].mean():.3f}"
    )

    print(
        f"Validation target rate: "
        f"{validation['maintenance_required'].mean():.3f}"
    )

    print(
        f"Test target rate: "
        f"{test['maintenance_required'].mean():.3f}\n"
    )

    # ---------------------------------------------------------
    # 2. Prepare features
    # ---------------------------------------------------------
    train_model_df = drop_unused_columns(train)
    validation_model_df = drop_unused_columns(validation)
    test_model_df = drop_unused_columns(test)

    X_train, y_train = split_features_target(train_model_df)
    X_val, y_val = split_features_target(validation_model_df)
    X_test, y_test = split_features_target(test_model_df)

    # ---------------------------------------------------------
    # 3. Candidate models
    # ---------------------------------------------------------
    candidates = {
        "LogisticRegression": build_baseline_model(),
        "RandomForest": build_random_forest(),
        "XGBoost": build_xgboost(),
    }

    results = []

    # ---------------------------------------------------------
    # 4. MLflow experiment
    # ---------------------------------------------------------
    mlflow.set_experiment("Property Maintenance Prediction")
    best_model = None
    best_run_id = None
    best_validation_score = -1
    for name, estimator in candidates.items():

        print(f"\nTraining {name}...")

        preprocessor = build_preprocessor()

        pipeline = Pipeline(
            [
                ("preprocessor", preprocessor),
                ("model", estimator),
            ]
        )

        with mlflow.start_run(run_name=name):

            # Train
            pipeline.fit(X_train, y_train)

            # Validation
            val_results = evaluate_model(
                pipeline,
                X_val,
                y_val,
            )
            validation_score = val_results["Recall"]
            if validation_score > best_validation_score:
                best_validation_score = validation_score
                best_model = name
                best_run_id = mlflow.active_run().info.run_id

            # Test
            test_results = evaluate_model(
                pipeline,
                X_test,
                y_test,
            )

            # -------------------------------------------------
            # Log basic experiment information
            # -------------------------------------------------
            mlflow.log_param("model", name)

            # -------------------------------------------------
            # Log validation metrics
            # -------------------------------------------------
            for metric, value in val_results.items():

                if isinstance(value, (int, float)):
                    mlflow.log_metric(
                        f"validation_{metric}",
                        value,
                    )

            # -------------------------------------------------
            # Log test metrics
            # -------------------------------------------------
            for metric, value in test_results.items():

                if isinstance(value, (int, float)):
                    mlflow.log_metric(
                        f"test_{metric}",
                        value,
                    )

            # -------------------------------------------------
            # Log trained model
            # -------------------------------------------------
            mlflow.sklearn.log_model(
                pipeline,
                name="model",
                skops_trusted_types=[
                    "builtins.object",
                    "numpy.dtype",
                    "sklearn.compose._column_transformer.make_column_selector",
                    "xgboost.core.Booster",
                    "xgboost.sklearn.XGBClassifier",
                ],
            )

            results.append(
                {
                    "model": name,
                    "split": "validation",
                    **val_results,
                }
            )

            results.append(
                {
                    "model": name,
                    "split": "test",
                    **test_results,
                }
            )

    # ---------------------------------------------------------
    # 5. Display results
    # ---------------------------------------------------------
    print("\nSUMMARY")

    print(
        pd.DataFrame(results).to_string(index=False)
    )
    mlflow.register_model(
        f"runs:/{best_run_id}/model",
        "PropertyMaintenanceModel",
    )


if __name__ == "__main__":
    run()