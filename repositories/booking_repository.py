from abc import ABC, abstractmethod
from typing import List

from models import Booking


class BookingRepository(ABC):

    @abstractmethod
    def save(self, booking: Booking) -> Booking:
        pass

    @abstractmethod
    def find_bookings_by_customer_session(self, session_id: int) -> List[Booking]:
        pass

class BookingRepositoryImpl(BookingRepository):
    def __init__(self):
        self.bookings = {}

    def save(self, booking: Booking) -> Booking:
        session_id = booking.customer_session.id 
        if session_id not in self.bookings:
            self.bookings[session_id] = []
        self.bookings[session_id].append(booking)
        return booking

    def find_bookings_by_customer_session(self, session_id: int) -> List[Booking]:
        return self.bookings.get(session_id,None)
