from functools import cached_property

from cloudflare import Cloudflare


class Client:
    def __init__(self, CLOUDFLARE_API_TOKEN):
        super().__init__()
        self.client = Cloudflare(api_token=CLOUDFLARE_API_TOKEN)

    @cached_property
    def accounts(self)-> list[str]:
        """
        required Authorization: `Account Settings: Read`
        """
        pages = self.client.accounts.list()
        return [_.id for _ in pages.result]
