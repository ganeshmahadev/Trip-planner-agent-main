from typing import Any

from pydantic import BaseModel

class ResponseModal(BaseModel):
    message: str
    success: bool
    data: Any | None

class TripAgentRequest(BaseModel):
    departureLocation: str
    destinationLocation: str
    startDate: str
    endDate: str
    transportationMode: str
    currency: str
    budget: str
    numberOfMembers: str
    