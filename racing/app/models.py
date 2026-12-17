from sqlalchemy import CheckConstraint, String,ForeignKey, DateTime, UniqueConstraint, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from decimal import Decimal

from app.database import Base

class Horse(Base):
    __tablename__="horses"
    __table_args__=(CheckConstraint("age>0",name="horse_age_positive"),)

    id: Mapped[int]= mapped_column(primary_key=True)
    name: Mapped[str]= mapped_column(String(100))
    age: Mapped[int]

class Racecourse(Base):
    __tablename__="racecourses"
    id: Mapped[int]= mapped_column(primary_key=True)
    name: Mapped[str]= mapped_column(String(100))
    city: Mapped[str]=mapped_column(String(100))

class Race(Base):
    __tablename__="races"
    id: Mapped[int]= mapped_column(primary_key=True,)
    name: Mapped[str]= mapped_column(String(100))
    racecourse_id: Mapped[int]=mapped_column(ForeignKey("racecourses.id"))
    scheduled_at:Mapped[datetime]=mapped_column(DateTime(timezone=True))
    status:Mapped[str]=mapped_column(String(20), default="SCHEDULED")

class Race_registrations(Base):
    __tablename__="race_registrations"
    __table_args__=(
        UniqueConstraint("race_id","horse_id",name="uq_registration_race_horse"),
        CheckConstraint("odds>1 AND odds<=100",name="race_registration_odds_range")
        )

    id:Mapped[int]=mapped_column(primary_key=True)
    race_id:Mapped[int]=mapped_column(ForeignKey("races.id"))
    horse_id:Mapped[int]=mapped_column(ForeignKey("horses.id"))
    odds:Mapped[Decimal]=mapped_column(Numeric(5,2))
    horse:Mapped[Horse]=relationship()
