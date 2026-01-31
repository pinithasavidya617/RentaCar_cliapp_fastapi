from fastapi import APIRouter, status, HTTPException
from rent_a_car.models.user_models import UserResponse, UserPatch, UserCreate,UserUpdate
from rent_a_car.dependency import user_service
from rent_a_car.repositories.user_reposiitory import UserRepository, UserException

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate)-> UserResponse:
    try:
        return user_service.create_user(user)
    except UserException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))

@router.get("/id/{user_id}")
def get_by_id(user_id:int)-> UserResponse:
    try:
        return user_service.get_by_id(user_id)
    except UserException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))


@router.get("/{name}")
def get_by_name(name : str) -> UserResponse:
    try:
        return user_service.get_by_name(name)
    except UserException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))


@router.get("/{email}")
def get_by_email(email:str) -> UserResponse:
    try:
        return user_service.get_by_email(email)
    except UserException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))


@router.put("/{user_id}")
def update_user(user_id: int, user: UserUpdate) -> UserResponse:
    try:
        return user_service.update_user(user_id, user)
    except UserException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))


@router.patch("/{user_id}")
def patch_user(user_id: int, user_patch: UserPatch) -> UserResponse:
    try:
        return user_service.patch_user(user_id, user_patch)
    except UserException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))


@router.delete("/{user_id}")
def get_by_id(user_id: int) -> UserResponse:
    try:
        return user_service.delete_user(user_id)
    except UserException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
