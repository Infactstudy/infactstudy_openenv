from models import Action

def grade_task(task_id: str, action: Action, env_state: dict) -> float:
    expected_map = {
        "easy": "an object remains at rest or in uniform motion unless acted by an external force",
        "medium": "5 m/s²",
        "hard": "using similar triangles from object and image distances we get 1/f = 1/v - 1/u"
    }
    expected = expected_map[task_id].lower()
    answer = action.answer.lower()
    exp_words = set(expected.split())
    ans_words = set(answer.split())
    if not exp_words:
        return 0.0
    return len(ans_words & exp_words) / len(exp_words)