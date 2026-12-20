from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import String, BigInteger, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base_model import BaseModel


if TYPE_CHECKING:
    from .artist_album import ArtistAlbum
    from .artist_track import ArtistTrack


class Artist(BaseModel):
    """Represents a Spotify artist.

    Stores the Spotify identifier for an artist and provides access to all
    events associated with it.
    """
    __tablename__ = "artist"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )
    spotify_id: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        unique=True
    )
    name: Mapped[str] = mapped_column(
        String(128),
        nullable=False
    )
    image_url: Mapped[str | None] = mapped_column(
        String(256),
        nullable=True
    )
    last_updated: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    artist_albums: Mapped[list["ArtistAlbum"]] = relationship(
        "ArtistAlbum",
        foreign_keys="ArtistAlbum.artist_id",
        back_populates="artist",
    )
    artist_tracks: Mapped[list["ArtistTrack"]] = relationship(
        "ArtistTrack",
        foreign_keys="ArtistTrack.artist_id",
        back_populates="artist",
    )
