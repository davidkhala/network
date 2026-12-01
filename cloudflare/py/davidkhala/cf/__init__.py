from functools import cached_property

from cloudflare import Cloudflare


class Client:
    def __init__(self, *args, CLOUDFLARE_API_TOKEN, **kwargs):
        super().__init__(*args, **kwargs)
        self.client = Cloudflare(api_token=CLOUDFLARE_API_TOKEN)

    @cached_property
    def account(self):
        _ = self.accounts
        assert len(_) == 1, "more than one account found"
        return _[0]

    @cached_property
    def accounts(self) -> list[str]:
        """
        required Authorization: `Account Settings: Read`
        """
        pages = self.client.accounts.list()
        return [_.id for _ in pages.result]
