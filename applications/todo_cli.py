"""A small in-memory task manager CLI."""


def main() -> None:
    tasks: list[str] = []
    while True:
        print("\n1 Add  2 List  3 Complete  4 Quit")
        choice = input("Choice: ").strip()
        if choice == "1":
            task = input("Task: ").strip()
            if task:
                tasks.append(task)
        elif choice == "2":
            for index, task in enumerate(tasks, 1):
                print(f"{index}. {task}")
            if not tasks:
                print("No tasks yet.")
        elif choice == "3":
            try:
                print("Completed:", tasks.pop(int(input("Task number: ")) - 1))
            except (ValueError, IndexError):
                print("Invalid task number.")
        elif choice == "4":
            break
        else:
            print("Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
