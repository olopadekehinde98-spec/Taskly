"""Account management for CloudDesk."""


class Account:
    def __init__(self, name: str, provider: str):
        self.name = name
        self.provider = provider

    def __repr__(self):
        return f"Account(name={self.name!r}, provider={self.provider!r})"


class AccountManager:
    def __init__(self):
        self._accounts: list[Account] = []

    def add_account(self, name: str, provider: str):
        self._accounts.append(Account(name, provider))

    def remove_account(self, name: str) -> bool:
        for account in self._accounts:
            if account.name == name:
                self._accounts.remove(account)
                return True
        return False

    def list_accounts(self):
        if not self._accounts:
            print("No accounts registered.")
            return
        print("\nRegistered Accounts:")
        for acc in self._accounts:
            print(f"  - {acc.name} ({acc.provider})")
