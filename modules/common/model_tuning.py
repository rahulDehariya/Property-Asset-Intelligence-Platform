from sklearn.model_selection import RandomizedSearchCV


def tune_classifier(
    model,
    X_train,
    y_train,
    param_distributions,
    scoring="f1",
    cv=5,
    n_iter=20,
    random_state=42,
):
    search = RandomizedSearchCV(
        estimator=model,
        param_distributions=param_distributions,
        n_iter=n_iter,
        scoring=scoring,
        cv=cv,
        random_state=random_state,
        n_jobs=-1,
    )
    search.fit(X_train, y_train)

    return search.best_estimator_

def tune_classifier(
    model,
    X_train,
    y_train,
    param_distributions,
    scoring="f1",
    cv=5,
    n_iter=20,
    random_state=42,
):

    search = RandomizedSearchCV(
        estimator=model,
        param_distributions=param_distributions,
        n_iter=n_iter,
        scoring=scoring,
        cv=cv,
        random_state=random_state,
        n_jobs=-1,
    )

    search.fit(X_train, y_train)

    print("=" * 60)
    print("Hyperparameter Tuning Results")
    print("=" * 60)
    print(f"Best Score      : {search.best_score_:.4f}")
    print(f"Best Parameters : {search.best_params_}")
    print("=" * 60)

    return (
        search.best_estimator_,
        search.best_params_,
        search.best_score_,
    )