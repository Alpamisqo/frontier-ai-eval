import json


def grade_responses(tasks, records):
    tasks_by_id = {task["id"]: task for task in tasks}
    for record in records:
        task = tasks_by_id[record["task_id"]]
        if record["error"]:
            status = "api_error"
        else:
            try:
                response = json.loads(record["text"])
            except (TypeError, ValueError):
                response = None
            answer = response.get("answer") if isinstance(response, dict) else None
            if not isinstance(answer, str):
                status = "parse_failure"
            else:
                status = "correct" if answer == task["expected"] else "incorrect"
        yield {
            "task_id": record["task_id"],
            "category": task["category"],
            "provider": record["provider"],
            "model": record["model"],
            "label": record.get("label", record["model"]),
            "run_index": record["run_index"],
            "status": status,
        }
