from fastapi import FastAPI, status, HTTPException, Depends
from schema import ShipmentSchemma, ShipmentResponse
import model
from UserService import add_shipments, get_all_shipment
from database import Base, engine, get_db
from sqlalchemy.orm import Session

Base.metadata.create_all(bind = engine)

app = FastAPI()


@app.post("/shipments", response_model=ShipmentResponse, status_code=status.HTTP_201_CREATED)
def create_new_shipment(shipment: ShipmentSchemma, db: Session = Depends(get_db)):
    new_shipment = add_shipments(shipment, db)

    if new_shipment == -1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã vận đơn đã tồn tại"
        )
    
    return new_shipment


@app.get("/shipments", response_model=list[ShipmentResponse], status_code=status.HTTP_200_OK)
def get_all(db: Session = Depends(get_db)):
    return get_all_shipment(db)