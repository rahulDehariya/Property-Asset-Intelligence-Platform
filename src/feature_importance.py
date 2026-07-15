import pandas as pd


def show_feature_importance(pipeline, X_train):
    """
    Display Random Forest feature importance.
    """

    preprocessor = pipeline.named_steps["preprocessor"]
    model = pipeline.named_steps["model"]

    feature_names = preprocessor.get_feature_names_out()

    importance = pd.DataFrame(
        {
            "Feature": feature_names,
            "Importance": model.feature_importances_,
        }
    )

    importance = (
        importance
        .sort_values("Importance", ascending=False)
        .reset_index(drop=True)
    )

    print("=" * 60)
    print("FEATURE IMPORTANCE")
    print("=" * 60)

    print(importance)

    return importance