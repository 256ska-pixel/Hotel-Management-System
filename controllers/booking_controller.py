from services.booking_service import BookingService
from dtos.generate_invoice_request_dto import GenerateInvoiceRequestDto
from dtos.generate_invoice_response_dto import GenerateInvoiceResponseDto
from dtos.make_booking_request_dto import MakeBookingRequestDto
from dtos.make_booking_response_dto import MakeBookingResponseDto
from dtos.response_status import ResponseStatus


class BookingController:
    def __init__(self, booking_service: BookingService):
        self.booking_service = booking_service

    def generate_invoice(self, request_dto: GenerateInvoiceRequestDto) -> GenerateInvoiceResponseDto:
        response_dto: GenerateInvoiceResponseDto = GenerateInvoiceResponseDto()

        try:
            invoice = self.booking_service.generate_invoice(
                user_id=request_dto.user_id
            )

            response_dto.response_status = ResponseStatus.SUCCESS
            response_dto.invoice = invoice

        except Exception as e:
            print(e)
            response_dto.response_status = ResponseStatus.FAILURE

        return response_dto

    def make_booking(self, request_dto: MakeBookingRequestDto) -> MakeBookingResponseDto:
        response_dto = MakeBookingResponseDto()
        try:
            booking = self.booking_service.make_booking(
                user_id=request_dto.user_id,
                booked_rooms=request_dto.rooms_to_be_booked,
            )
            response_dto.booking = booking
            response_dto.response_status = ResponseStatus.SUCCESS
        except Exception as e:
            print(e)
            response_dto.response_status = ResponseStatus.FAILURE
        return response_dto