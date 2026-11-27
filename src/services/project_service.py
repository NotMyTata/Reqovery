from typing import TypedDict, Callable


class ProjectData(TypedDict):
    path: str
    csv: str
    url: str
    model: str


def create_project(
    data: ProjectData,
    report_progress: Callable[[int, str], None]
):
    report_progress(10, "Initializing project...")

    # Your backend processing
    report_progress(30, "Reading CSV...")

    # Process CSV

    report_progress(60, "Analyzing project...")

    # Your LLM processing

    report_progress(90, "Saving results...")

    # Save results

    report_progress(100, "Completed!")

    return {"status": "success"}