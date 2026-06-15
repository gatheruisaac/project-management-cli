from models.user import User
from models.project import Project
from models.task import Task
from services.storage import save,load



class ProjectManager:


    def __init__(self):

        self.data = load()



    def create_user(self,name,email):

        user = {
            "id":len(self.data["users"])+1,
            "name":name,
            "email":email
        }

        self.data["users"].append(user)

        save(self.data)

        return user



    def list_users(self):

        return self.data["users"]



    def create_project(self,name,user_id):

        project = {

            "id":len(self.data["projects"])+1,
            "name":name,
            "owner":user_id,
            "tasks":[]

        }

        self.data["projects"].append(project)

        save(self.data)

        return project



    def add_task(self,project_id,title):

        task={

            "id":len(self.data["tasks"])+1,
            "title":title,
            "completed":False

        }


        self.data["tasks"].append(task)

        save(self.data)

        return task



    def complete_task(self,task_id):

        for task in self.data["tasks"]:

            if task["id"] == int(task_id):

                task["completed"]=True
                save(self.data)

                return True
            

        return False