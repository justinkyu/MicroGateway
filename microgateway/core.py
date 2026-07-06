import subprocess

def show():

    print()
    print("MicroGateway")
    print("=" * 40)

    cmds = [
        ["ip","route"],
        ["route","-n"]
    ]

    for cmd in cmds:
        try:
            result = subprocess.check_output(
                cmd,
                text=True,
                stderr=subprocess.DEVNULL
            )
            print(result)
            return
        except:
            pass

    print("No routing command available.")
