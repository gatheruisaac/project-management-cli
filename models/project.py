class Project:


    def __init__(self, project_id, name, owner):
        self.id = project_id
        self.name = name
        self.owner = owner
        self.tasks = []


    def add_task(self, task):
        self.tasks.append(task)


    def to_dict(self):

        return {
            "id": self.id,
            "name": self.name,
            "owner": self.owner,
            "tasks": self.tasks
        }