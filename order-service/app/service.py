from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models import Order, OrderItem
from app.config import ErrorNotFound
from app.schemas import OrderCreateSchema, OrderReadSchema
from app.api_clients import CatalogClient, PaymentSchema, PaymentClient


class OrderService:
    def __init__(
        self, db: Session,
        catalog_client: CatalogClient,
        payment_client: PaymentClient
    ):
        self.db = db
        self.catalog_client = catalog_client
        self.payment_client = payment_client


    def create(self, order_data: OrderCreateSchema) -> OrderReadSchema:
        products = []
        for item in order_data.items:
            product = self.catalog_client.get_product(item.product_id)
            products.append({
                'product_id': product['id'],
                'product_name': product['name'],
                'quantity': item.quantity,
                'unit_price': product['price']
            })
        total_amount = sum([product['unit_price'] * product['quantity'] for product in products])
        order = Order(user_id=order_data.user_id, status='created', total_amount=total_amount)
        self.db.add(order)
        self.db.flush()


        payment_payload = PaymentSchema(
            order_id=str(order.id),
            user_id=str(order.user_id),
            amount=total_amount
        )

        order.items = [OrderItem(order_id=order.id, **product) for product in products]
        self.db.commit()

        self.payment_client.create_payment(payment_payload)
        
        return OrderReadSchema.model_validate(order)

        

    def get(self, order_id: str):
        order = self.db.get(Order, order_id)
        if order is None:
            raise ErrorNotFound
        return order


    def get_all(self):
        stmt = select(Order)
        return list(self.db.scalars(stmt).all())