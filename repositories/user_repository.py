from typing import Optional
from models.user import User
from abc import ABC, abstractmethod


class UserRepository(ABC):
    @abstractmethod
    def find_by_id(self, user_id: int) -> Optional[User]:
        pass

    @abstractmethod
    def save(self, user: User) -> User:
        # Implementation goes here
        pass

class UserRepositoryImpl(UserRepository):
    def __init__(self):
        self.users = {}

    def find_by_id(self, user_id: int) -> Optional[User]:
        return self.users.get(user_id,None)

    def save(self, user: User) -> User:
        self.users[user.id] = user
        return user