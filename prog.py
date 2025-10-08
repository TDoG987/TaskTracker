import argparse
import json
import os
from datetime import datetime

def get_id(path: str) -> int:
    try:
        with open(path, "r") as f:
            data = json.load(f)

        last_item = data[-1]
        return last_item["id"] + 1
    
    except FileNotFoundError:
        return 1
    
    except IndexError:
        return 1
    

def add_task(path: str, name: str, time: str, id: int) -> None:
    if os.path.exists(path):
        with open(path, "r") as f:
            data = json.load(f)

        # Turn data into json data
        data.append({"name": name, "id": id, "time-created": time})

        with open(path, "w") as f:
            json.dump(data, f, indent=4)

    else:
        data = [{"name": name, "id": id, "time-created": time}]

        with open(path, "w") as f:
            json.dump(data, f, indent=4)

    print(id)

def list_tasks(path: str) -> None:
    try:
        with open(path, "r") as f:
            data = json.load(f)
        
        indent = '\t'

        for task in data:
            old_indent = indent
            
            if len(old_indent) > len(indent):
                indent = old_indent

            for _ in range(len(task["name"]) // 4):
                indent += '\t'

        for task in data:
            id = task["id"]
            name = task["name"]
            time_created = task["time-created"]

            print(f"ID: {id}\t| Name: {name}{indent if indent != '' else '\t'}| Time created: {time_created}")

    except FileNotFoundError:
        raise FileNotFoundError("Add a task first")

def remove_task(path: str, id: int) -> None:
    if os.path.exists(path):
        with open(path, "r") as f:
            data = json.load(f)
        
        task_deleted = False
        i = 0
        for task in data:
            if task['id'] == id:
                del data[i]
                task_deleted = True
            i += 1
        
        with open(path, "w") as f:
            json.dump(data, f, indent=4)
        
        if not task_deleted:
            raise ValueError("Task doesn't exist")
    
    else:
        raise FileNotFoundError("Create a task first")

if __name__ == '__main__':
    path = 'tasks.json'

    parser = argparse.ArgumentParser(epilog="See 'python prog.py -h <command>' for help with specific commands")
    sub_parsers = parser.add_subparsers(dest="command", metavar="command")
    sub_parsers.required = True

    sub_parser = sub_parsers.add_parser("add", help="add a task")
    sub_parser.add_argument("-n", "--name", help="name of the task")

    sub_parser = sub_parsers.add_parser("remove", help="remove a task")
    sub_parser.add_argument("-i", "--id", type=int, help="id of the task")

    sub_parser = sub_parsers.add_parser("list", help="list tasks")

    args = parser.parse_args()

    match(args.command):
        case 'add':
            if args.name == None:
                raise ValueError("Argument 'name' was not given")
            
            id = get_id(path)
            time = datetime.now().strftime("%d-%m-%Y %H:%M")

            add_task(path, args.name, time, id)

        case 'list':
            list_tasks(path)

        case 'remove':
            if args.id == None:
                raise ValueError("Argument 'id' was not given")
            
            remove_task(path, args.id)

        case _:
            raise ValueError("No value for command")