from models import Observation, Action, State

class InfactStudyEnv:
    def __init__(self):
        self.tasks = {
            "easy": {
                "question": "What is Newton's first law of motion?",
                "subject": "Physics",
                "context": "Class 11",
                "expected": "an object remains at rest or in uniform motion unless acted by an external force"
            },
            "medium": {
                "question": "A force of 10 N acts on a mass of 2 kg. Find acceleration.",
                "subject": "Physics",
                "context": "F = ma",
                "expected": "5 m/s²"
            },
            "hard": {
                "question": "Derive the lens formula 1/f = 1/v - 1/u for a convex lens.",
                "subject": "Physics",
                "context": "Ray optics",
                "expected": "using similar triangles from object and image distances we get 1/f = 1/v - 1/u"
            }
        }
        self.current_task = None
        self.done = False

    def reset(self, task_id):
        if task_id not in self.tasks:
            raise ValueError("Invalid task")
        self.current_task = task_id
        self.done = False
        data = self.tasks[task_id]
        return Observation(
            task_id=task_id,
            question=data["question"],
            subject=data["subject"],
            context=data["context"]
        )

    def step(self, action):
        if self.done:
            raise RuntimeError("Episode done")
        expected = self.tasks[self.current_task]["expected"].lower()
        answer = action.answer.lower()
        expected_words = set(expected.split())
        answer_words = set(answer.split())
        if not expected_words:
            reward = 0.0
        else:
            overlap = len(answer_words & expected_words)
            reward = overlap / len(expected_words)
        self.done = True
        obs = self.reset(self.current_task)
        return obs, reward, self.done, {"expected": expected}

    def state(self):
        return State(
            task_id=self.current_task,
            step_count=1 if self.done else 0,
            done=self.done,
            last_reward=None
        )