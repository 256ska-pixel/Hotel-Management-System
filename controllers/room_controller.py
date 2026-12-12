from services import RoomService
from dtos import (
    GetRoomsRequestDto,
    GetRoomsResponseDto,
    AddRoomRequestDto,
    AddRoomResponseDto,
    ResponseStatus,
)


class RoomController:
    def __init__(self, room_service: RoomService):
        self.room_service = room_service

    def get_rooms(self, request_dto: GetRoomsRequestDto) -> GetRoomsResponseDto:
        response_dto = GetRoomsResponseDto()
        try:
            rooms = self.room_service.get_rooms(request_dto.room_type)
            response_dto.response_status = ResponseStatus.SUCCESS
            response_dto.rooms = rooms
            return response_dto
        except Exception:
            response_dto.response_status = ResponseStatus.FAILURE
            return response_dto

    def add_room(self, request_dto: AddRoomRequestDto) -> AddRoomResponseDto:
        response_dto = AddRoomResponseDto()
        try:
            room = self.room_service.add_room(
                request_dto.user_id,
                request_dto.room_name,
                request_dto.price,
                request_dto.room_type,
                request_dto.description,
            )
            response_dto.room = room
            response_dto.response_status = ResponseStatus.SUCCESS
            return response_dto
        except Exception:
            response_dto.response_status = ResponseStatus.FAILURE
            return response_dto