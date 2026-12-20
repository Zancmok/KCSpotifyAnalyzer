from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import String, BigInteger, Integer, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base_model import BaseModel


if TYPE_CHECKING:
    from .listen import Listen
    from .album import Album
    from .artist_track import ArtistTrack


class Track(BaseModel):
    """Represents a Spotify track.

    Stores the Spotify identifier for a track and provides access to all
    listening events associated with it.
    """
    __tablename__ = "track"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )
    spotify_id: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
        unique=True
    )
    album_id: Mapped[int] = mapped_column(
        ForeignKey("album.id")
    )
    name: Mapped[str] = mapped_column(
        String(128),
        nullable=False
    )
    duration_ms: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    disc_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    track_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )
    explicit: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False
    )
    is_playable: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False
    )
    is_local: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False
    )
    last_updated: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False
    )

    album: Mapped["Album"] = relationship("Album", foreign_keys=[album_id], back_populates="tracks")
    listens: Mapped[list["Listen"]] = relationship(
        "Listen",
        foreign_keys="Listen.track_id",
        back_populates="track"
    )
    artist_tracks: Mapped[list["ArtistTrack"]] = relationship(
        "ArtistTrack",
        foreign_keys="ArtistTrack.track_id",
        back_populates="track",
    )
