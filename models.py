from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class MaysonIntegrations(Base):
    __tablename__ = "mayson_integrations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    provider = Column(String)
    access_token = Column(String)
    token_type = Column(String)
    refresh_token = Column(String, nullable=True)
    expires_in = Column(Integer, nullable=True)
    expires_at = Column(DateTime, server_default=text_sql("now()"))
    scope = Column(String, nullable=True)
    token_metadata = Column(String, nullable=True)
    is_active = Column(Integer)
    connected_at = Column(DateTime, server_default=text_sql("now()"))
    updated_at = Column(DateTime, server_default=text_sql("now()"))


class Payments(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    subscription_id = Column(Integer, nullable=True)
    amount = Column(Float)
    currency = Column(String, nullable=True)
    status = Column(String)
    paid_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    payment_method_last4 = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Plans(Base):
    __tablename__ = "plans"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    price = Column(Float)
    billing_cycle = Column(String)
    features = Column(String, nullable=True)
    is_active = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Profiles(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    full_name = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class RazorpayPayments(Base):
    __tablename__ = "razorpay_payments"

    id = Column(String, primary_key=True)
    order_id = Column(String)
    payment_id = Column(String, nullable=True)
    amount = Column(Integer, nullable=True)
    currency = Column(String, nullable=True)
    status = Column(String)
    plan_id = Column(String, nullable=True)
    environment = Column(String, nullable=True)
    raw_payload = Column(String, nullable=True)
    time_created = Column(String, nullable=True)
    time_updated = Column(String, nullable=True)


class RazorpayPlans(Base):
    __tablename__ = "razorpay_plans"

    id = Column(String, primary_key=True)
    plan_id = Column(String)
    plan_name = Column(String)
    amount = Column(Integer)
    currency = Column(String)
    period = Column(String)
    interval = Column(Integer)
    environment = Column(String)
    is_active = Column(Boolean)
    raw_response = Column(String, nullable=True)
    time_created = Column(String, nullable=True)
    time_updated = Column(String, nullable=True)


class RazorpaySubscriptions(Base):
    __tablename__ = "razorpay_subscriptions"

    id = Column(String, primary_key=True)
    subscription_id = Column(String)
    plan_id = Column(String)
    status = Column(String)
    total_count = Column(Integer, nullable=True)
    paid_count = Column(Integer, nullable=True)
    remaining_count = Column(Integer, nullable=True)
    customer_notify = Column(Integer, nullable=True)
    charge_at = Column(Integer, nullable=True)
    current_start = Column(Integer, nullable=True)
    current_end = Column(Integer, nullable=True)
    environment = Column(String, nullable=True)
    raw_payload = Column(String, nullable=True)
    time_created = Column(String, nullable=True)
    time_updated = Column(String, nullable=True)


class Subscriptions(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    plan_id = Column(Integer, nullable=True)
    status = Column(String)
    start_date_dt = Column(DateTime, server_default=text_sql("now()"))
    renewal_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    cancelled_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


