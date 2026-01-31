from dataclasses import dataclass
from typing import Optional

from rent_a_car.models.user_models import UserResponse, UserPatch, UserCreate, UserUpdate, UserBase
from rent_a_car.repositories.user_reposiitory import UserException, UserRepository

@dataclass
class UserService:
    user_repository : UserRepository

    def create_user(self, user: UserCreate)-> UserResponse:
        return self.user_repository.create_user(user)

    def get_by_id(self, user_id:int)-> UserResponse:
        return self.user_repository.get_by_id(user_id)

    def update_user(self, user_id:int, user:UserUpdate) -> UserResponse:
        return self.user_repository.update_user(user_id, user)

    def get_by_name(self, name: str) -> Optional[UserResponse]:
        return self.user_repository.get_by_name(name)

    def get_by_email(self, email: str) -> Optional[UserResponse]:
        return self.user_repository.get_by_email(email)

    def patch_user(self, user_id: int, user_patch: UserPatch) -> UserResponse:
        return self.user_repository.patch_user(user_id, user_patch)

    def delete_user(self, user_id: int) -> UserResponse:
        return self.user_repository.delete_user(user_id)