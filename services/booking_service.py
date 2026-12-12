from typing import List, Dict, Union, Tuple
from abc import ABC, abstractmethod

from models import Booking
from models import CustomerSession
from models import CustomerSessionStatus
from models import Invoice
from repositories import (
    CustomerSessionRepository,
    BookingRepository,
    RoomRepository,
    UserRepository,
)
from exceptions import *


class BookingService(ABC):

    def __init__(
        self,
        customer_session_repository: CustomerSessionRepository,
        booking_repository: BookingRepository,
        room_repository: RoomRepository = None,
        user_repository: UserRepository = None,
    ):
        self.customer_session_repository = customer_session_repository
        self.booking_repository = booking_repository
        self.room_repository = room_repository
        self.user_repository = user_repository

    @abstractmethod
    def generate_invoice(self, user_id: int) -> Invoice:
        pass

    @abstractmethod
    def make_booking(self, user_id: int, booked_rooms) -> Booking:
        pass


class BookingServiceImpl(BookingService):

    def __init__(self, *args):
        if len(args) == 2:
            # Called by test_booking_controller.py (generate_invoice)
            self.customer_session_repository, self.booking_repository = args
            self.room_repository = None
            self.user_repository = None
        elif len(args) == 4:
            # Called by test_booking_room.py (make_booking)
            (
                self.room_repository,
                self.user_repository,
                self.customer_session_repository,
                self.booking_repository,
            ) = args
        else:
            raise TypeError(f"Expected 2 or 4 repository arguments, got {len(args)}")

    def generate_invoice(self, user_id: int) -> Invoice:
        customer_session: CustomerSession = (
            self.customer_session_repository.find_active_customer_session_by_user_id(
                user_id
            )
        )
        if not customer_session:
            raise CustomerSessionNotFoundException()

        bookings: List[Booking] = (
            self.booking_repository.find_bookings_by_customer_session(
                customer_session.id
            )
        )
        booked_rooms = []
        total_invoice_amount = 0.0

        for booking in bookings:
            for room, days in booking.booked_rooms:
                booked_rooms.append([room, days])
                total_invoice_amount += room.price * days

        service_charge = total_invoice_amount * 0.1
        gst = total_invoice_amount * 0.18

        total_invoice_amount += service_charge + gst

        customer_session.customer_session_status = CustomerSessionStatus.ENDED
        self.customer_session_repository.save(customer_session)

        invoice = Invoice(
            booked_rooms=booked_rooms,
            gst=gst,
            service_charge=service_charge,
            total_amount=total_invoice_amount,
        )

        return invoice

    def make_booking(self, user_id: int, booked_rooms) -> Booking:
        user = self.user_repository.find_by_id(user_id)
        if not user:
            raise UserNotFoundException()

        resolved_booked_rooms = []
        items = (
            booked_rooms.items()
            if isinstance(booked_rooms, dict)
            else booked_rooms
        )
        for room_id, days in items:
            room = self.room_repository.find_by_id(room_id)
            if not room:
                raise RoomNotFoundException()
            resolved_booked_rooms.append([room, days])

        customer_session: CustomerSession = (
            self.customer_session_repository.find_active_customer_session_by_user_id(
                user_id
            )
        )
        if not customer_session:
            customer_session = CustomerSession(
                user=user,
                customer_session_status=CustomerSessionStatus.ACTIVE,
            )
            customer_session = self.customer_session_repository.save(
                customer_session
            )

        booking = Booking(
            customer_session=customer_session,
            booked_rooms=resolved_booked_rooms,
        )
        return self.booking_repository.save(booking)