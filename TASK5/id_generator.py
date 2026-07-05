# id_generator.py

def generate_task_id(tasks):

    if len(tasks) == 0:
        return "TSK1001"

    last_id = tasks[-1].task_id

    try:

        number = int(last_id.replace("TSK", ""))

    except:

        number = 1000

    return f"TSK{number + 1}"