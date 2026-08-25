from cgitb import reset

from fastapi import APIRouter, Depends, Query, HTTPException
from sqlmodel import Session, select, func

from database import get_session
from models import ReviewRead, ReviewCreate, Review, ReviewUpdate

router = APIRouter(prefix="/reviews", tags=["reviews"])

@router.post("/", response_model=ReviewRead)
def create_review(
        reviews: ReviewCreate,
        session: Session = Depends(get_session)
):
    db_review = Review(**reviews.model_dump())
    session.add(db_review)
    session.commit()
    session.refresh(db_review)
    return db_review

@router.post("/", response_model=[ReviewRead])
def list_review(
        play_name: str | None =  Query(None),
        skip: int = Query(0, ge=0),
        limit: int = Query(10, ge=1, le=50),
        session: Session = Depends(get_session),
):
    query = select(Review)
    if play_name:
        query = query.where(Review.play_name == play_name)

    query = query.offset(skip).limit(limit)
    reviews = session.exec(query).all()

    return reviews

@router.get("/average/{play_name}")
def get_average_rating(play_name: str, session: Session = Depends(get_session)):
    results = session.exec(select(func.avg(Review.rating), func.count(Review.id)).where(
        Review.play_name == play_name
    )).first()

    avg_rating, total_reviews = results

    if total_reviews == 0:
        raise HTTPException(status_code=404, detail="NO Review found!")

    return {
        "play_name": play_name,
        "average_rating": round(avg_rating, 2),
        "total_reviews": total_reviews
    }

@router.get("{/review_id}", response_model=ReviewRead)
def get_review(review_id: str, session: Session = Depends(get_session)):
    review = session.get(Review, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="No Review")

    return review

@router.patch("{review_id}", response_model=ReviewRead)
def update_review(review_id: str, update: ReviewUpdate, session: Session = Depends(get_session)):
    review = session.get(Review, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="No Review")

    update_data = update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(review, key, value)

    session.add(review)
    session.commit()
    session.refresh(review)
    return  review



