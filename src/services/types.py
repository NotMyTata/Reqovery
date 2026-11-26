from typing import Literal

entry_status = Literal["Scouting", "Understanding", "Generating", "Validating", "Evaluating", "Completed", "Failed", "Pending", "Cancelled"]
pipeline_status = Literal["Running", "Completed", "Failed", "Pending"]