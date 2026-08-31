from pydantic import BaseModel


class MaintenanceRequest(BaseModel):
    property_type: str
    zone: str
    city: str

    floors: float
    total_area: float
    room_count: float

    building_age_years: float
    renovation_known_by_snapshot: float
    years_since_last_renovation: float

    maintenance_jobs_180d: float
    maintenance_cost_180d: float
    emergency_jobs_180d: float
    high_priority_jobs_180d: float
    avg_completion_days_180d: float
    days_since_last_maintenance: float

    inspections_180d: float
    avg_condition_score_180d: float
    avg_issues_found_180d: float
    latest_condition_score: float
    latest_issues_found: float

    complaints_180d: float
    unresolved_complaints_180d: float

    snapshot_month: float

    completion_history_missing: float
    inspection_history_missing: float
    maintenance_history_missing: float


class MaintenanceResponse(BaseModel):
    maintenance_required: int
    risk_probability: float