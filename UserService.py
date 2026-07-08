from model import ShipmentModel
from schema import ShipmentSchemma
from sqlalchemy.orm import Session

def add_shipments(shipment: ShipmentSchemma, db: Session):

    existed_shipment = db.query(ShipmentModel).filter(ShipmentModel.tracking_number == shipment.tracking_number).first()

    if existed_shipment:
        return -1
    
    new_shipment = ShipmentModel(
        tracking_number = shipment.tracking_number
    )

    db.add(new_shipment)
    db.commit()
    db.refresh(new_shipment)

    return new_shipment


def get_all_shipment(db: Session):
    return db.query(ShipmentModel).all()