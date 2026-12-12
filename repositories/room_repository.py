from typing import List
from models import Room, RoomType
from abc import ABC, abstractmethod


class RoomRepository(ABC):

    @abstractmethod
    def add(self, room: Room) -> Room:
        pass

    @abstractmethod
    def get_rooms(self) -> List[Room]:
        pass

    @abstractmethod
    def get_rooms_by_room_type(self, room_type: RoomType) -> List[Room]:
        pass

    @abstractmethod
    def save(self, room: Room) -> Room:
        pass

class RoomRepositoryImpl(RoomRepository):
    def __init__(self):
        self.rooms = {}
        self.rooms[RoomType.DELUXE] = []
        self.rooms[RoomType.STUDIO] = []
        self.rooms[RoomType.SUPER_DELUXE] = []
        self.rooms[RoomType.SUITE] = []
        

    def add(self, room: Room) -> Room:
        self.rooms[room.room_type].append(room)
        return self.rooms[room.room_type][-1]

    def get_rooms(self) -> List[Room]:
        return [room for rooms_list in list(self.rooms.values()) for room in rooms_list]

    def get_rooms_by_room_type(self, room_type: RoomType) -> List[Room]:
        if isinstance(room_type, str):
            room_type = RoomType[room_type]
        return self.rooms.get(room_type,self.get_rooms())

    def save(self, room: Room) -> Room:
        return self.add(room)

class RoomRepositoryImpl2(RoomRepository):
    def __init__(self):
        self.rooms: dict[int, Room] = {}
        self.id_counter: int = 1

    def add(self, room: Room) -> Room:
        if room.id is None:
            room.id = self.id_counter
            self.id_counter += 1
        self.rooms[room.id] = room
        return room

    def save(self, room: Room) -> Room:
        return self.add(room)

    def find_by_id(self, room_id: int) -> Optional[Room]:
        return self.rooms.get(room_id)

    def get_rooms(self) -> List[Room]:
        return list(self.rooms.values())

    def get_rooms_by_room_type(self, room_type: RoomType) -> List[Room]:
        return [
            room for room in self.rooms.values()
            if room.room_type == room_type
        ]