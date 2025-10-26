from prefect import flow, task

@task
def create_message():
    msg = "Hello CB"
    return(msg)

@task
def create_another():
    msg2 = "Hello JLO"
    return(msg2)

@flow
def hello_world():
    task_message = create_message()
    print(task_message)
    second_message = create_another()
    print(second_message)

if __name__ == "__main__":
    hello_world()


#flow is the entire workflow
#task is a sub thing in the flow
#run is just each time it has been run