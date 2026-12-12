from typing import List, Optional
from abc import ABC, abstractmethod
from models.room import Room
from models.room_type import RoomType
from models.user import User
from models.user_type import UserType
from repositories import RoomRepository, UserRepository


class RoomService(ABC):

    def __init__(
        self,
        room_repository: RoomRepository,
        user_repository: Optional[UserRepository] = None,
    ):
        self.room_repository = room_repository
        self.user_repository = user_repository

    @abstractmethod
    def get_rooms(self, room_type: str) -> List[Room]:
        pass

    @abstractmethod
    def add_room(
        self,
        user_id: int,
        room_name: str,
        price: float,
        room_type: str,
        description: str,
    ) -> Room:
        pass


class RoomServiceImpl(RoomService):

    def get_rooms(self, room_type: str) -> List[Room]:
        return self.room_repository.get_rooms_by_room_type(room_type)

    def add_room(
        self,
        user_id: int,
        room_name: str,
        price: float,
        room_type: str,
        description: str,
    ) -> Room:
        user: Optional[User] = self.user_repository.find_by_id(user_id)
        if not user or user.user_type != UserType.ADMIN:
            raise PermissionError("User does not exist or is not an admin")

        resolved_room_type = (
            RoomType(room_type) if isinstance(room_type, str) else room_type
        )

        room = Room(
            room_name=room_name,
            price=price,
            room_type=room_type,
            description=description,
        )
        room.name = room_name
        room.price = price
        room.room_type = resolved_room_type
        room.description = description

        return self.room_repository.save(room)