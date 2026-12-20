from typing import TYPE_CHECKING
from sqlalchemy import BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base_model import BaseModel


if TYPE_CHECKING:
    from .artist import Artist
    from .album import Album


class ArtistAlbum(BaseModel):
    """Represents a connection of an Artist and an Album."""
    __tablename__ = "artistalbum"

    artist_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("artist.id"),
        primary_key=True
    )
    album_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("album.id"),
        primary_key=True
    )

    artist: Mapped["Artist"] = relationship("Artist", foreign_keys=[artist_id], back_populates="artist_albums")
    album: Mapped["Album"] = relationship("Album", foreign_keys=[album_id], back_populates="artist_albums")
