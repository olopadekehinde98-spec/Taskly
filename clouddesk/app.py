"""Core application logic for CloudDesk."""

from clouddesk.account import AccountManager


class CloudDesk:
    def __init__(self):
        self.name = "CloudDesk"
        self.account_manager = AccountManager()

    def run(self):
        print(f"Welcome to {self.name} - Cloud Account Manager")
        self._menu()

    def _menu(self):
        options = {
            "1": ("List accounts", self.account_manager.list_accounts),
            "2": ("Add account", self._add_account),
            "3": ("Remove account", self._remove_account),
            "4": ("Exit", None),
        }

        while True:
            print("\n--- CloudDesk Menu ---")
            for key, (label, _) in options.items():
                print(f"  {key}. {label}")

            choice = input("Select an option: ").strip()

            if choice == "4":
                print("Goodbye!")
                break
            elif choice in options:
                _, action = options[choice]
                action()
            else:
                print("Invalid option. Please try again.")

    def _add_account(self):
        name = input("Account name: ").strip()
        provider = input("Cloud provider (e.g. AWS, GCP, Azure): ").strip()
        self.account_manager.add_account(name, provider)
        print(f"Account '{name}' added.")

    def _remove_account(self):
        name = input("Account name to remove: ").strip()
        removed = self.account_manager.remove_account(name)
        if removed:
            print(f"Account '{name}' removed.")
        else:
            print(f"Account '{name}' not found.")
