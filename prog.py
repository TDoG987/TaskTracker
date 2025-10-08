import argparse
import json
import os
from datetime import datetime

def get_id(path: str) -> int:
    try:
        with open(path, "r") as f:
            data = json.load(f)
        print(data)
        last_item = data[-1]
        print(last_item)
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
    pass

def remove_task(path: str, id: str) -> None:
    pass

if __name__ == '__main__':
    path = 'tasks.json'

    parser = argparse.ArgumentParser(epilog="See 'python prog.py -h <command>' for help with specific commands")
    sub_parsers = parser.add_subparsers(dest="command", metavar="command")
    sub_parsers.required = True

    sub_parser = sub_parsers.add_parser("add", help="add a task")
    sub_parser.add_argument("-n", "--name", help="name of the task")

    args = parser.parse_args()

    match(args.command):
        case 'add':
            if args.name == None:
                raise ValueError("Argument 'name' was not given")
            id = get_id(path)
            time = datetime.now().strftime("%d-%m-%Y %H:%M")
            add_task(path, args.name, time, id)
        case _:
            raise ValueError("No value for command")