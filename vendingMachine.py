class VendingMachine:
    def __init__(self, product: str, remaining: int, capacity: int) -> None:
        self._product = product
        self._remaining = remaining
        self._capacity = capacity

    def get_product(self) -> str:
        return self._product

    def get_remaining(self) -> int:
        return self._remaining

    def get_capacity(self) -> int:
        return self._capacity

    def set_product(self, new_product: str) -> None:
        self._product = new_product

    def buy(self, k: int) -> int:
        if k <= 0:
            return 0

        if k >= self._remaining:
            actual = self._remaining
            self._remaining = 0
        else:
            actual = k
            self._remaining -= k
        return actual

    def stock(self, k: int) -> int:
        if k <= 0:
            return 0

        space_left = self._capacity - self._remaining
        if k >= space_left:
            actual = space_left
            self._remaining = self._capacity
        else:
            actual = k
            self._remaining += k
        return actual


def main() -> None:
    vm = VendingMachine("Pepsi", remaining=50, capacity=50)

    print(f"The vending machine sells {vm.get_product()}.")

    while True:
        operation = input("Buy, stock or quit: ").strip().lower()

        if operation == "quit":
            break

        if operation not in ("buy", "stock"):
            print("Invalid operation.")
            print()
            continue

        while True:
            amount_str = input("Amount: ")
            try:
                amount = int(amount_str)
                break
            except ValueError:
                print("The amount must be an integer.")
                print()

        if operation == "buy":
            vm.buy(amount)
        else:  # "stock"
            vm.stock(amount)

        print(f"Remaining: {vm.get_remaining()}")
        print()


if __name__ == "__main__":
    main()
