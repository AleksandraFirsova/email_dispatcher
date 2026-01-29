class EmailAddress:
    def __init__(self, address: str):
        address = self.normalize_address(address)
        if self._check_correct_email(address):
            self._address = address
        else:
            raise ValueError("Invalid email address")

    @property
    def address(self):
        return self._address

    @property
    def masked(self):
        local, domain = self._address.split("@")
        first_two = local[:2]
        return f"{first_two}***@{domain}"

    @staticmethod
    def normalize_address(address) -> str:
        return address.lower().strip()

    def _check_correct_email(self, address: str) -> bool:
        return '@' in address and address.endswith(('.com', '.ru', '.net'))
