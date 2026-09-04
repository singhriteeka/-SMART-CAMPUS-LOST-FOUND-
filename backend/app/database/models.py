from datetime import datetime
from decimal import Decimal
from enum import Enum as PyEnum

from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    DateTime,
    Enum,
    ForeignKey,
    Index,
    Integer,
    JSON,
    Numeric,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class UserRole(str, PyEnum):
    USER = "user"
    ADMIN = "admin"


class ItemType(str, PyEnum):
    LOST = "LOST"
    FOUND = "FOUND"


class ItemStatus(str, PyEnum):
    LOST = "LOST"
    FOUND = "FOUND"
    CLAIMED = "CLAIMED"
    RESOLVED = "RESOLVED"


class MatchLevel(str, PyEnum):
    STRONG_MATCH = "STRONG_MATCH"
    HIGH_POSSIBLE_MATCH = "HIGH_POSSIBLE_MATCH"
    POSSIBLE_MATCH = "POSSIBLE_MATCH"
    WEAK_MATCH = "WEAK_MATCH"


class MatchStatus(str, PyEnum):
    SUGGESTED = "SUGGESTED"
    CONFIRMED = "CONFIRMED"
    REJECTED = "REJECTED"


class ClaimStatus(str, PyEnum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    CANCELLED = "CANCELLED"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    role: Mapped[UserRole] = mapped_column(
        Enum(
            UserRole,
            values_callable=lambda enum_class: [item.value for item in enum_class],
            native_enum=True,
        ),
        nullable=False,
        default=UserRole.USER,
        server_default="user",
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default="1",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    items: Mapped[list["Item"]] = relationship(
        "Item",
        back_populates="reporter",
    )

    claims: Mapped[list["Claim"]] = relationship(
        "Claim",
        foreign_keys="Claim.claimant_id",
        back_populates="claimant",
    )

    reviewed_claims: Mapped[list["Claim"]] = relationship(
        "Claim",
        foreign_keys="Claim.reviewed_by",
        back_populates="reviewer",
    )

    audit_logs: Mapped[list["AuditLog"]] = relationship(
        "AuditLog",
        back_populates="user",
    )


class Item(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    item_code: Mapped[str] = mapped_column(
        String(6),
        nullable=False,
        unique=True,
    )

    type: Mapped[ItemType] = mapped_column(
        Enum(
            ItemType,
            native_enum=True,
        ),
        nullable=False,
    )

    item_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    category: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    color: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    brand: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    model: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    serial_number: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    location: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    latitude: Mapped[Decimal | None] = mapped_column(
        Numeric(10, 7),
        nullable=True,
    )

    longitude: Mapped[Decimal | None] = mapped_column(
        Numeric(10, 7),
        nullable=True,
    )

    identifying_details: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    reported_by: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "users.id",
            name="fk_items_reported_by",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    status: Mapped[ItemStatus] = mapped_column(
        Enum(
            ItemStatus,
            native_enum=True,
        ),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    reporter: Mapped["User"] = relationship(
        "User",
        back_populates="items",
    )

    images: Mapped[list["ItemImage"]] = relationship(
        "ItemImage",
        back_populates="item",
        cascade="all, delete-orphan",
    )

    lost_matches: Mapped[list["Match"]] = relationship(
        "Match",
        foreign_keys="Match.lost_item_id",
        back_populates="lost_item",
    )

    found_matches: Mapped[list["Match"]] = relationship(
        "Match",
        foreign_keys="Match.found_item_id",
        back_populates="found_item",
    )

    claims: Mapped[list["Claim"]] = relationship(
        "Claim",
        back_populates="item",
    )

    __table_args__ = (
        CheckConstraint(
            "(latitude IS NULL OR (latitude >= -90 AND latitude <= 90))",
            name="chk_items_latitude",
        ),
        CheckConstraint(
            "(longitude IS NULL OR (longitude >= -180 AND longitude <= 180))",
            name="chk_items_longitude",
        ),
        Index("idx_items_type_status", "type", "status"),
        Index("idx_items_category", "category"),
        Index("idx_items_reported_by", "reported_by"),
        Index("idx_items_location", "location"),
        Index("idx_items_created_at", "created_at"),
        Index("idx_items_serial_number", "serial_number"),
    )


class ItemImage(Base):
    __tablename__ = "item_images"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    item_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "items.id",
            name="fk_item_images_item",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    file_path: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )

    original_filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    mime_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    file_size: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )

    item: Mapped["Item"] = relationship(
        "Item",
        back_populates="images",
    )


class Match(Base):
    __tablename__ = "matches"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    match_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        unique=True,
    )

    lost_item_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "items.id",
            name="fk_matches_lost_item",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    found_item_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "items.id",
            name="fk_matches_found_item",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    score: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
    )

    match_level: Mapped[MatchLevel] = mapped_column(
        Enum(
            MatchLevel,
            native_enum=True,
        ),
        nullable=False,
    )

    status: Mapped[MatchStatus] = mapped_column(
        Enum(
            MatchStatus,
            native_enum=True,
        ),
        nullable=False,
        default=MatchStatus.SUGGESTED,
        server_default="SUGGESTED",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )

    confirmed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    lost_item: Mapped["Item"] = relationship(
        "Item",
        foreign_keys=[lost_item_id],
        back_populates="lost_matches",
    )

    found_item: Mapped["Item"] = relationship(
        "Item",
        foreign_keys=[found_item_id],
        back_populates="found_matches",
    )

    __table_args__ = (
        UniqueConstraint(
            "lost_item_id",
            "found_item_id",
            name="uq_matches_lost_found",
        ),
        CheckConstraint(
            "score >= 0 AND score <= 100",
            name="chk_matches_score",
        ),
        Index("idx_matches_lost_item", "lost_item_id"),
        Index("idx_matches_found_item", "found_item_id"),
        Index("idx_matches_status", "status"),
        Index("idx_matches_score", "score"),
    )


class Claim(Base):
    __tablename__ = "claims"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    claim_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        unique=True,
    )

    item_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "items.id",
            name="fk_claims_item",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    claimant_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "users.id",
            name="fk_claims_claimant",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    claim_description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    status: Mapped[ClaimStatus] = mapped_column(
        Enum(
            ClaimStatus,
            native_enum=True,
        ),
        nullable=False,
        default=ClaimStatus.PENDING,
        server_default="PENDING",
    )

    reviewed_by: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey(
            "users.id",
            name="fk_claims_reviewer",
            ondelete="RESTRICT",
        ),
        nullable=True,
    )

    reviewed_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    item: Mapped["Item"] = relationship(
        "Item",
        back_populates="claims",
    )

    claimant: Mapped["User"] = relationship(
        "User",
        foreign_keys=[claimant_id],
        back_populates="claims",
    )

    reviewer: Mapped["User | None"] = relationship(
        "User",
        foreign_keys=[reviewed_by],
        back_populates="reviewed_claims",
    )

    __table_args__ = (
        Index("idx_claims_item", "item_id"),
        Index("idx_claims_claimant", "claimant_id"),
        Index("idx_claims_status", "status"),
        Index("idx_claims_reviewer", "reviewed_by"),
    )


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    user_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey(
            "users.id",
            name="fk_audit_logs_user",
            ondelete="SET NULL",
        ),
        nullable=True,
    )

    action: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    entity_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    entity_id: Mapped[int | None] = mapped_column(
        BigInteger,
        nullable=True,
    )

    details: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
    )

    user: Mapped["User | None"] = relationship(
        "User",
        back_populates="audit_logs",
    )

    __table_args__ = (
        Index("idx_audit_logs_user", "user_id"),
        Index("idx_audit_logs_entity", "entity_type", "entity_id"),
        Index("idx_audit_logs_action", "action"),
        Index("idx_audit_logs_created_at", "created_at"),
    )
