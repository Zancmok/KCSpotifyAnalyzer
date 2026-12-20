from typing import TYPE_CHECKING
from sqlalchemy import BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base_model import BaseModel


if TYPE_CHECKING:
    from .artist import Artist
    from .track import Track


class ArtistTrack(BaseModel):
    """Represents a connection of an Artist and a Track."""
    __tablename__ = "artisttrack"

    artist_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("artist.id"),
        primary_key=True
    )
    track_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("track.id"),
        primary_key=True
    )

    artist: Mapped["Artist"] = relationship("Artist", foreign_keys=[artist_id], back_populates="artist_tracks")
    track: Mapped["Track"] = relationship("Track", foreign_keys=[track_id], back_populates="artist_tracks")
