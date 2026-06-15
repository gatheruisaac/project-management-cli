import argparse
from services.manager import ProjectManager
from rich import print


manager = ProjectManager()



def run():

    parser = argparse.ArgumentParser(
        description="Project Management CLI"
    )


    sub = parser.add_subparsers(
        dest="command"
    )


    user = sub.add_parser("add-user")

    user.add_argument("name")

    user.add_argument("email")



    project=sub.add_parser("add-project")

    project.add_argument(
        "--title",
        required=True)

    project.add_argument(
        "--user",
        required=True)



    task=sub.add_parser("add-task")

    task.add_argument(
        "--project",
        required=True)

    task.add_argument(
        "--title",
        required=True)



    complete=sub.add_parser("complete-task")

    complete.add_argument("id")



    args=parser.parse_args()



    if args.command=="add-user":

        print(
            manager.create_user(
                args.name,
                args.email
            )
        )


    elif args.command=="add-project":

        print(
            manager.create_project(
                args.title,
                args.user
            )
        )


    elif args.command=="add-task":

        print(
            manager.add_task(
                args.project,
                args.title
            )
        )


    elif args.command=="complete-task":

        result = manager.complete_task(args.id)

        if result:

            print("[green]Task completed[/green]")

        else:

            print("[red]Task not found[/red]")