from task import Task

class Job:

    def __init__(self, name: str):
        self._name = name
        self._tasks: list[Task] = [ ]

    def get_name(self):
        return self._name
    
    def get_tasks(self):
        return self._tasks
    
    def add_task(self, task: Task):
        self._tasks.append(task)

    