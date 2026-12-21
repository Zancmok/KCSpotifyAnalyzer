# pylint: disable=too-few-public-methods

import strawberry
from datetime import datetime


@strawberry.type
class User:
    """GraphQL representation of a user.

    Exposes user profile information returned through the GraphQL API.
    """

    id: int
    spotify_id: str
    name: str
    image_url: str | None
    joined_at: datetime
    last_upload: datetime | None
