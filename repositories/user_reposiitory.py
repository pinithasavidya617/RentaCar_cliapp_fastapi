from datetime import datetime
from typing import Dict, Optional
from rent_a_car.models.user_models import UserBase, UserCreate, UserPatch, UserUpdate, UserResponse


class UserException(Exception):
    pass


class UserRepository:

    def __init__(self):
        self.__users : Dict[int, UserResponse] = {}
        self.__counter : int = 1

    def create_user(self, user: UserCreate) -> UserResponse:
        for user_obj in self.__users.values():
            if user_obj.email == user.email:
                raise UserException("Email already exists!")

        user_object = UserResponse(
            id=self.__counter,
            name=user.name,
            nic=user.nic,
            email=user.email,
            address=user.address,
            phone_number=user.phone_number,
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat()
        )

        self.__users[self.__counter] = user_object
        self.__counter += 1
        return user_object

    def get_by_id(self, user_id:int)-> UserResponse:
        if user_id is None:
            raise UserException("User id seems empty!")

        return self.__users.get(user_id)

    def update_user(self, user_id:int, user:UserUpdate) -> UserResponse:
        if self.get_by_id(user_id) is None:
            raise UserException("User id not found!")

        existing_user = self.__users[user_id]
        updated_user = UserResponse(
            id=user_id,
            name=user.name,
            nic=user.nic,
            email=user.email,
            address=user.address,
            phone_number=user.phone_number,
            created_at=existing_user.created_at,
            updated_at=datetime.now().isoformat()
        )

        self.__users[user_id] = updated_user
        return updated_user

    def get_by_name(self, name:str) -> Optional[UserResponse]:
        for user in self.__users.values():
            if user.name == name:
                return user

        raise UserException("User not found!")

    def get_by_email(self, email:str)-> Optional[UserResponse]:
        for user in self.__users.values():
            if user.email == email:
                return user
        raise None

    def patch_user(self, user_id:int, user_patch:UserPatch) -> UserResponse:
        if self.get_by_id(user_id) is None:
            raise UserException("User id not found!")

        existing_user = self.__users[user_id]
        updated_data = user_patch.model_dump(exclude_unset=True)
        updated_user = existing_user.model_copy(update=updated_data)
        self.__users[user_id] = updated_user

        return updated_user

    def delete_user(self, user_id : int)-> UserResponse:
        if self.get_by_id(user_id) is None:
            raise UserException("User id not found!")

        return self.__users.pop(user_id)

    # def list_users(self):
    #     return list(self.__users.values())