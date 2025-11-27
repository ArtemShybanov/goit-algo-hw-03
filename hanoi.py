def move_disk(pins: dict[str, list[int]], from_pin: str, to_pin: str) -> None:
    disk = pins[from_pin].pop() # take top disk
    pins[to_pin].append(disk) # put it on target pin

    print(f"Transfer disk from {from_pin} to {to_pin}: {disk}")
    print(f"Current state: {pins}")


def hanoi(n: int, source: str, target: str, buffer: str,
          pins: dict[str, list[int]]) -> None:
    """
    move n disks from 'source' to 'target' using 'buffer'
    """
    if n == 0:
        return

    # Move n-1 smaller disks to buffer
    hanoi(n - 1, source, buffer, target, pins)

    # Move the largest disk to target
    move_disk(pins, source, target)

    # Move n-1 disks from buffer on the largest disk
    hanoi(n - 1, buffer, target, source, pins)


if __name__ == "__main__":
    # Input number of disks
    while True:
        try:
            n = int(input("Provide amount of disks: "))
            if n <= 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter positive number!")

    # Initial state: biggest on the bottom = n, smallest = 1
    pins = {
        'A': list(range(n, 0, -1)),
        'B': [],
        'C': []
    }

    print(f"Current state: {pins}")
    hanoi(n, 'A', 'C', 'B', pins)