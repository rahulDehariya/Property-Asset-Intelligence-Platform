from modules.dashboard.dashboard_dataset import load_dashboard_dataset
from modules.dashboard.dashboard_metrics import calculate_dashboard_metrics

df = load_dashboard_dataset()

metrics = calculate_dashboard_metrics(df)

print(metrics)