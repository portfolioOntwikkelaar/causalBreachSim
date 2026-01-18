from core.simulator import CausalSimulator

def main():
    sim = CausalSimulator()

    print("Causal Breach Simulator")
    print("commands: add, remove, show, branch, switch, export, quit")

    while True:
        try:
            cmd = input("> ").strip().split()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting simulator.")
            break

        if not cmd:
            continue

        if cmd[0] == "add":
            if len(cmd) < 3:
                print("usage: add <id> <year> [requires...]")
                continue
            _, id, year, *requires = cmd
            sim.add(id, int(year), requires)

        elif cmd[0] == "remove":
            if len(cmd) < 2:
                print("usage: remove <id>")
                continue
            sim.remove(cmd[1])

        elif cmd[0] == "show":
            sim.show()

        elif cmd[0] == "branch":
            if len(cmd) < 2:
                print("usage: branch <name>")
                continue
            sim.branch(cmd[1])

        elif cmd[0] == "switch":
            if len(cmd) < 2:
                print("usage: switch <name>")
                continue
            sim.switch(cmd[1])

        elif cmd[0] == "export":
            sim.export_json()
            print("Exported to timeline.json")

        elif cmd[0] == "quit":
            break

        else:
            print("unknown command")

if __name__ == "__main__":
    main()