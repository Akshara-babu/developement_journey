
prompt=input("enter prompt:")

match prompt:

    case "start":print("system starting")

    case "stop":print("system stoping")

    case"restart":print("system restarting")

    case _:print("invalid....")


