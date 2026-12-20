from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import String, BigInteger, Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base_model import BaseModel


if TYPE_CHECKING:
    from .track import Track
    from .artist_album import ArtistAlbum


class Album(BaseModel):
    """Represents a Spotify album.

    Stores the Spotify identifier for an album and provides access to all
    events associated with it.
    """
    __tablename__ = "album"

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
    album_type: Mapped[str] = mapped_column(
        String(16),
        nullable=False
    )
    total_tracks: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    release_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )
    last_updated: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    tracks: Mapped[list["Track"]] = relationship(
        "Track",
        foreign_keys="Track.album_id",
        back_populates="album"
    )
    artist_albums: Mapped[list["ArtistAlbum"]] = relationship(
        "ArtistAlbum",
        foreign_keys="ArtistAlbum.album_id",
        back_populates="album",
    )
