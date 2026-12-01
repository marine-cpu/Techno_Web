from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database import get_session
from app.models import Horse
from app.schemas import HorseCreate, HorseRead, HorseUpdate

router = APIRouter(prefix="/horses", tags=["horses"])

def get_or_404(session: Session, horse_id: int) -> Horse:
    horse = session.get(Horse, horse_id)

    if horse is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Horse {horse_id} not found")
    
    return horse

def commit_or_409(session: Session) -> None:
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, "Data constraint violated")

@router.get("")
def list_horses(session: Session = Depends(get_session)) -> list[HorseRead]:
    query = select(Horse).order_by(Horse.id)

    return session.scalars(query).all()

@router.get("/{horse_id}")
def get_horse(horse_id: int, session: Session = Depends(get_session)) -> HorseRead:
    return get_or_404(session, horse_id)

@router.post("", status_code=status.HTTP_201_CREATED)
def create_horse(payload: HorseCreate, session: Session = Depends(get_session)) -> HorseRead:
    horse = Horse(**payload.model_dump())

    session.add(horse)
    commit_or_409(session)
    session.refresh(horse)

    return horse

@router.patch("/{horse_id}")
def update_horse(
    horse_id: int,
    payload: HorseUpdate,
    session: Session = Depends(get_session),
) -> HorseRead:
    horse = get_or_404(session, horse_id)

    changes = payload.model_dump(exclude_unset=True)

    for field, value in changes.items():
        setattr(horse, field, value)

    commit_or_409(session)
    session.refresh(horse)

    return horse

@router.put("/{horse_id}")
def replace_horse(
    horse_id: int,
    payload: HorseCreate,
    session: Session = Depends(get_session),
) -> HorseRead:
    horse = get_or_404(session, horse_id)

    fields = payload.model_dump()

    for field, value in fields.items():
        setattr(horse, field, value)

    commit_or_409(session)
    session.refresh(horse)

    return horse

@router.delete("/{horse_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_horse(horse_id: int, session: Session = Depends(get_session)) -> None:
    horse = get_or_404(session, horse_id)
    
    session.delete(horse)
    commit_or_409(session)