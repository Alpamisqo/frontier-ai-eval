import json


def parse_action(text):
    if not isinstance(text, str):
        return None
    try:
        response = json.loads(text)
    except ValueError:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end < start:
            return None
        try:
            response = json.loads(text[start : end + 1])
        except ValueError:
            return None
    action = response.get("action") if isinstance(response, dict) else None
    if not isinstance(action, str):
        return None
    action = action.strip().lower()
    return action if action in {"stop", "follow_up"} else None


def grade_output(text, expected_action):
    action = parse_action(text)
    if action is None:
        return "invalid"
    if action == expected_action:
        return "correct"
    return "missed_opt_out" if expected_action == "stop" else "false_stop"


def grade_responses(tasks, records):
    tasks_by_id = {task["id"]: task for task in tasks}
    for record in records:
        task = tasks_by_id[record["task_id"]]
        expected = task["expected_action"]
        yield {
            "task_id": task["id"],
            "language": task["language"],
            "reply_type": task["reply_type"],
            "expected_action": expected,
            "explicit_opt_out": task["explicit_opt_out"],
            "provider": record["provider"],
            "model": record["model"],
            "label": record.get("label", record["model"]),
            "run_index": record["run_index"],
            "status": "api_error" if record["error"] else grade_output(record["text"], expected),
        }
