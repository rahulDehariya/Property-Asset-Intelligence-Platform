"""Train the maintenance model using the validated temporal dataset.

Milestone 3 will extend this script with final model selection and tuning.
For now, use the fast baseline experiment to compare candidate models.
"""

from modules.maintenance.train_baseline import run


if __name__ == "__main__":
    run()
