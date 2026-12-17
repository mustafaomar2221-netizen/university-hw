# تمرین ۴ — Banking Transaction Simulator

from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from tempfile import TemporaryDirectory


# InvalidAmountError برای ورودی نامعتبر و InsufficientFundsError
# برای برداشت بیشتر از موجودی است. خطاهای فایل در منو جداگانه مدیریت می‌شوند.
# موجودی پس از نوشتن موفق تراکنش تغییر می‌کند.
class InvalidAmountError(Exception):
    pass


class InsufficientFundsError(Exception):
    pass


def parse_amount(value: str) -> Decimal:
    try:
        amount = Decimal(value.strip())
        if not amount.is_finite() or amount <= 0:
            raise InvalidAmountError("Enter an amount greater than zero.")

        rounded = amount.quantize(Decimal("0.01"))
    except InvalidOperation as error:
        raise InvalidAmountError("Enter a valid numeric amount.") from error

    if rounded != amount:
        raise InvalidAmountError("Use at most two decimal places.")

    return rounded


class Account:
    def __init__(self, log_path: Path) -> None:
        self._balance = Decimal("0.00")
        self._log_path = log_path

    @property
    def balance(self) -> Decimal:
        return self._balance

    def deposit(self, value: str) -> None:
        amount = parse_amount(value)
        self._record_transaction("DEPOSIT", amount, self._balance + amount)

    def withdraw(self, value: str) -> None:
        amount = parse_amount(value)

        if amount > self._balance:
            raise InsufficientFundsError("The account has insufficient funds.")

        self._record_transaction("WITHDRAW", amount, self._balance - amount)

    def _record_transaction(
        self, operation: str, amount: Decimal, new_balance: Decimal
    ) -> None:
        timestamp = datetime.now().isoformat(timespec="seconds")

        with self._log_path.open("a", encoding="utf-8") as file:
            file.write(
                f"{timestamp} | {operation} | "
                f"Amount: {amount:.2f} | Balance: {new_balance:.2f}\n"
            )

        self._balance = new_balance


def run_tests() -> None:
    with TemporaryDirectory() as folder:
        log_path = Path(folder) / "test_transactions.txt"
        account = Account(log_path)

        account.deposit("100.00")
        assert account.balance == Decimal("100.00")
        print("PASS 1 - Successful deposit")

        account.withdraw("30.00")
        assert account.balance == Decimal("70.00")
        print("PASS 2 - Successful withdrawal")

        rejected_operations = [
            ("Non-numeric amount", account.deposit, "abc", InvalidAmountError),
            ("Negative amount", account.deposit, "-10", InvalidAmountError),
            ("Zero amount", account.withdraw, "0", InvalidAmountError),
            ("Insufficient funds", account.withdraw, "71", InsufficientFundsError),
        ]

        for number, (label, operation, value, expected_error) in enumerate(
            rejected_operations, start=3
        ):
            try:
                operation(value)
            except expected_error:
                assert account.balance == Decimal("70.00")
                print(f"PASS {number} - {label}")
            else:
                raise AssertionError(f"{label}: expected an exception")

        # پوشه به‌جای فایل داده شده تا خطای نوشتن آزمایش شود.
        bad_account = Account(Path(folder))
        try:
            bad_account.deposit("10")
        except OSError:
            assert bad_account.balance == Decimal("0.00")
            print("PASS 7 - Log failure leaves balance unchanged")
        else:
            raise AssertionError("Expected a file error")

        with log_path.open("r", encoding="utf-8") as file:
            records = file.readlines()

        assert len(records) == 2
        print("PASS 8 - Only successful transactions were recorded")


def main() -> None:
    # موجودی در هر اجرا از صفر شروع می‌شود. فایل سوابق را نگه می‌دارد.
    account = Account(Path("transactions.txt"))

    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Show balance")
        print("4. Run tests")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "0":
            break
        if choice == "3":
            print(f"Balance: {account.balance:.2f} AFN")
            continue
        if choice == "4":
            run_tests()
            continue
        if choice not in {"1", "2"}:
            print("Unsupported menu option.")
            continue

        try:
            amount = input("Amount in AFN: ")
            if choice == "1":
                account.deposit(amount)
            else:
                account.withdraw(amount)
        except InvalidAmountError as error:
            print(f"Invalid amount: {error}")
        except InsufficientFundsError as error:
            print(error)
        except OSError as error:
            print(f"Could not save the transaction: {error}")
        else:
            print(f"Transaction successful. Balance: {account.balance:.2f} AFN")
        finally:
            print("Transaction attempt completed.")


if __name__ == "__main__":
    main()


# گزینهٔ ۴ خروجی زیر را برای عکس تحویل نمایش می‌دهد.
# PASS 1 - Successful deposit
# PASS 2 - Successful withdrawal
# PASS 3 - Non-numeric amount
# PASS 4 - Negative amount
# PASS 5 - Zero amount
# PASS 6 - Insufficient funds
# PASS 7 - Log failure leaves balance unchanged
# PASS 8 - Only successful transactions were recorded