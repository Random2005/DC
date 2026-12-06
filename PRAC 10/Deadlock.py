# Edge Chasing Distributed Deadlock Detection

# Wait-for graph
# P0 waits for P1
# P1 waits for P2
# P2 waits for P0

wait = [
    [0, 1, 0],
    [0, 0, 1],
    [1, 0, 0]
]

n = len(wait)


def edge_chasing(init):
    print("\nInitiating process:", "P" + str(init))

    visited = set()

    def send_probe(current):
        visited.add(current)

        for next_process in range(n):

            if wait[current][next_process] == 1:

                print(
                    "Probe sent:",
                    "P" + str(init),
                    "P" + str(current),
                    "P" + str(next_process)
                )

                if next_process == init:
                    return True

                if next_process not in visited:
                    if send_probe(next_process):
                        return True

        return False

    if send_probe(init):
        print("\nDistributed Deadlock Detected!")
    else:
        print("\nNo Deadlock Detected!")


# Start edge chasing from P0
edge_chasing(0)