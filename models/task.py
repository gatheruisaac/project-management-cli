class Task:

    def __init__(self, task_id, title):
        self.id = task_id
        self.title = title
        self.completed = False
        self.contributors = []


    def complete(self):
        self.completed = True


    def add_contributor(self, user):
        self.contributors.append(user)


    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
            "contributors": self.contributors
        }