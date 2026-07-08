from pydantic import BaseModel, Field

class ShipmentSchemma(BaseModel):
    tracking_number: str


class ShipmentResponse(BaseModel):
    id: int
    tracking_number: str
    status: str