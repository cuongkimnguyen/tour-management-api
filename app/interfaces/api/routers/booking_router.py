from fastapi import APIRouter, Depends, HTTPException
from app.domain.bookings.entities import Booking
from app.application.bookings.use_cases import CreateQuote, HoldSeats, ConfirmPayment
from app.interfaces.api.deps import require_permissions

router = APIRouter()

@router.post("/bookings", response_model=Booking)
async def create_quote(quote: CreateQuote, user=Depends(require_permissions(["bookings.write"]))):
    return await CreateQuote.execute(quote)

@router.post("/bookings/{id}/hold")
async def hold_seats(id: int, minutes: int = 30, user=Depends(require_permissions(["bookings.write"]))):
    result = await HoldSeats.execute(id, minutes)
    if not result:
        raise HTTPException(status_code=404, detail="Booking not found or already held")
    return {"message": "Seats held successfully"}

@router.post("/bookings/{id}/payments/confirm")
async def confirm_payment(id: int, amount: float, currency: str, provider: str, tx_ref: str, user=Depends(require_permissions(["payments.write"]))):
    result = await ConfirmPayment.execute(id, amount, currency, provider, tx_ref)
    if not result:
        raise HTTPException(status_code=404, detail="Booking not found or payment confirmation failed")
    return {"message": "Payment confirmed successfully"}