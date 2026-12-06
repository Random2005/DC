reply = [True, True, True]


def request(process_id: int) -> bool:
    print(f"P{process_id} requests critical section")
    for i in range(len(reply)):
        if i != process_id:
            print(f"P{i} replies OK")
    return True


def main() -> None:
    p = 1

    if request(p):
        print(f"P{p} enters critical section")
        print(f"P{p} exits critical section")


if __name__ == "__main__":
    main()