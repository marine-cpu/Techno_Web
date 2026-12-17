from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.database import get_session
from app.models import Racecourse
from app.schemas import RacecourseRead,ApiResponse

router = APIRouter(prefix="/racecourses", tags=["racecourses"])

def get_or_404(session: Session, racecourse_id: int) -> Racecourse:
    racecourse = session.get(Racecourse, racecourse_id)

    if racecourse is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Racecourse {racecourse_id} not found")
    return racecourse

@router.get("")
def list_racecourse(session: Session = Depends(get_session)) -> ApiResponse[list[RacecourseRead]]:
    query = select(Racecourse).order_by(Racecourse.id)
    racecourses = [RacecourseRead.model_validate(r) for r in session.scalars(query).all()]
    return ApiResponse(data=racecourses, message="All racecourses retrieved")

@router.get("/{racecourse_id}")
def get_racecourse(racecourse_id: int, session: Session = Depends(get_session)) -> ApiResponse[RacecourseRead]:
    racecourse = get_or_404(session, racecourse_id)
    found_racecourse = RacecourseRead.model_validate(racecourse)
    return ApiResponse(data=found_racecourse, message=f"Racecourse #{racecourse_id} retrieved")

