from abc import ABC, abstractmethod
from typing import Optional

from models import CustomerSession


class CustomerSessionRepository(ABC):

    @abstractmethod
    def save(self, customer_session: CustomerSession) -> CustomerSession:
        pass

    @abstractmethod
    def find_active_customer_session_by_user_id(self, user_id: int) -> Optional[CustomerSession]:
        pass

class CustomerSessionRepositoryImpl(CustomerSessionRepository):
    def __init__(self):
        self.sessions = {}

    def save(self, customer_session: CustomerSession) -> CustomerSession:
        self.sessions[customer_session.user.id] = customer_session
        return self.sessions[customer_session.user.id]

    def find_active_customer_session_by_user_id(self, user_id: int) -> Optional[CustomerSession]:
        return self.sessions.get(user_id,None)
