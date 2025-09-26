from fastapi import APIRouter, Depends, HTTPException,Query
from sqlalchemy.orm import Session,joinedload
from app.db.base import Base
from app.schemas.user import UserCreate, UserLogin, Token
from app.schemas.group import GroupCreate,GroupResponse
from app.models.user import User,Group,Medicine
from app.core.security import create_access_token
from app.db.session import get_db,engine
from .helper import Pagination ,paginate
router = APIRouter()
Base.metadata.create_all(bind=engine)



@router.post("/register", response_model=Token)
def register(user: UserCreate, db: Session = Depends(get_db)):
 
    # hashed = pwd_context.hash(user.password)
    db_user = User(username=user.username, password=user.password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    token = create_access_token({"sub": db_user.username})
    return {"access_token": token}

@router.post("/login", response_model=Token)
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username,User.password==user.password).first()
    if not db_user :
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": db_user.username})
    return {"access_token": token}

@router.post("/logout")
def logout():
    # In JWT, logout is handled client-side (just discard token)
    return {"message": "Logged out successfully"}




@router.post("/group")
def group_create(group: GroupCreate, db: Session = Depends(get_db)):

    # 1️⃣ Create the Group
    new_group = Group(name=group.name)
    db.add(new_group)
    db.commit()           # commit to get the new_group.id
    db.refresh(new_group) # refresh to access new_group.id

    # 2️⃣ Create Medicines
    for med in group.medicines:
        new_med = Medicine(
            name=med.name,
            duration=med.duration.dict(),  # convert Pydantic model to dict for JSON field
            instruction=med.instruction,
            group_id=new_group.id           # link to the newly created group
        )
        db.add(new_med)

    db.commit()

    return {"msg": "Group and medicines created successfully"}

@router.get("/groplist", response_model=Pagination[GroupResponse])
def groupslist(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1),
    db: Session = Depends(get_db)
):
    query = db.query(Group).options(joinedload(Group.medicines))
    total, items = paginate(query, page, size)
    return Pagination(
        total=total,
        page=page,
        size=size,
        items=items
    )
