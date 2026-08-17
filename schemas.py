from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonIntegrations(BaseModel):
    provider: str
    access_token: str
    token_type: str
    refresh_token: Optional[str]=None
    expires_in: Optional[Union[int, float]]=None
    expires_at: datetime.time
    scope: Optional[str]=None
    token_metadata: Optional[str]=None
    is_active: int
    connected_at: datetime.time
    updated_at: datetime.time


class ReadMaysonIntegrations(BaseModel):
    provider: str
    access_token: str
    token_type: str
    refresh_token: Optional[str]=None
    expires_in: Optional[Union[int, float]]=None
    expires_at: datetime.time
    scope: Optional[str]=None
    token_metadata: Optional[str]=None
    is_active: int
    connected_at: datetime.time
    updated_at: datetime.time
    class Config:
        from_attributes = True


class Payments(BaseModel):
    user_id: Optional[Union[int, float]]=None
    subscription_id: Optional[Union[int, float]]=None
    amount: float
    currency: Optional[str]=None
    status: str
    paid_at_dt: Optional[Any]=None
    payment_method_last4: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    user_id: Optional[Union[int, float]]=None
    subscription_id: Optional[Union[int, float]]=None
    amount: float
    currency: Optional[str]=None
    status: str
    paid_at_dt: Optional[Any]=None
    payment_method_last4: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Plans(BaseModel):
    name: str
    price: float
    billing_cycle: str
    features: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPlans(BaseModel):
    name: str
    price: float
    billing_cycle: str
    features: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RazorpayPayments(BaseModel):
    id: str
    order_id: str
    payment_id: Optional[str]=None
    amount: Optional[Union[int, float]]=None
    currency: Optional[str]=None
    status: str
    plan_id: Optional[str]=None
    environment: Optional[str]=None
    raw_payload: Optional[str]=None
    time_created: Optional[str]=None
    time_updated: Optional[str]=None


class ReadRazorpayPayments(BaseModel):
    id: str
    order_id: str
    payment_id: Optional[str]=None
    amount: Optional[Union[int, float]]=None
    currency: Optional[str]=None
    status: str
    plan_id: Optional[str]=None
    environment: Optional[str]=None
    raw_payload: Optional[str]=None
    time_created: Optional[str]=None
    time_updated: Optional[str]=None
    class Config:
        from_attributes = True


class RazorpayPlans(BaseModel):
    id: str
    plan_id: str
    plan_name: str
    amount: int
    currency: str
    period: str
    interval: int
    environment: str
    is_active: bool
    raw_response: Optional[str]=None
    time_created: Optional[str]=None
    time_updated: Optional[str]=None


class ReadRazorpayPlans(BaseModel):
    id: str
    plan_id: str
    plan_name: str
    amount: int
    currency: str
    period: str
    interval: int
    environment: str
    is_active: bool
    raw_response: Optional[str]=None
    time_created: Optional[str]=None
    time_updated: Optional[str]=None
    class Config:
        from_attributes = True


class RazorpaySubscriptions(BaseModel):
    id: str
    subscription_id: str
    plan_id: str
    status: str
    total_count: Optional[Union[int, float]]=None
    paid_count: Optional[Union[int, float]]=None
    remaining_count: Optional[Union[int, float]]=None
    customer_notify: Optional[Union[int, float]]=None
    charge_at: Optional[Union[int, float]]=None
    current_start: Optional[Union[int, float]]=None
    current_end: Optional[Union[int, float]]=None
    environment: Optional[str]=None
    raw_payload: Optional[str]=None
    time_created: Optional[str]=None
    time_updated: Optional[str]=None


class ReadRazorpaySubscriptions(BaseModel):
    id: str
    subscription_id: str
    plan_id: str
    status: str
    total_count: Optional[Union[int, float]]=None
    paid_count: Optional[Union[int, float]]=None
    remaining_count: Optional[Union[int, float]]=None
    customer_notify: Optional[Union[int, float]]=None
    charge_at: Optional[Union[int, float]]=None
    current_start: Optional[Union[int, float]]=None
    current_end: Optional[Union[int, float]]=None
    environment: Optional[str]=None
    raw_payload: Optional[str]=None
    time_created: Optional[str]=None
    time_updated: Optional[str]=None
    class Config:
        from_attributes = True


class Subscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_id: Optional[Union[int, float]]=None
    status: str
    start_date_dt: Any
    renewal_date_dt: Optional[Any]=None
    cancelled_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSubscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_id: Optional[Union[int, float]]=None
    status: str
    start_date_dt: Any
    renewal_date_dt: Optional[Any]=None
    cancelled_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlans(BaseModel):
    name: str = Field(..., max_length=50)
    price: Any = Field(...)
    billing_cycle: str = Field(..., max_length=20)
    features: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlansId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=50)
    price: Any = Field(...)
    billing_cycle: str = Field(..., max_length=20)
    features: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    user_id: Optional[Union[int, float]]=None
    subscription_id: Optional[Union[int, float]]=None
    amount: Any = Field(...)
    currency: Optional[str]=None
    status: str = Field(..., max_length=20)
    paid_at_dt: Optional[str]=None
    payment_method_last4: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    subscription_id: Optional[Union[int, float]]=None
    amount: Any = Field(...)
    currency: Optional[str]=None
    status: str = Field(..., max_length=20)
    paid_at_dt: Optional[str]=None
    payment_method_last4: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_id: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=20)
    start_date_dt: str = Field(..., max_length=100)
    renewal_date_dt: Optional[str]=None
    cancelled_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    plan_id: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=20)
    start_date_dt: str = Field(..., max_length=100)
    renewal_date_dt: Optional[str]=None
    cancelled_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRazorpayIntegrationVerify(BaseModel):
    razorpay_order_id: str = Field(..., max_length=255)
    razorpay_payment_id: str = Field(..., max_length=255)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostRazorpayIntegrationSubscriptions(BaseModel):
    plan_id: str = Field(..., max_length=255)
    total_count: int = Field(...)
    quantity: Optional[int]=None
    customer_notify: Optional[bool]=None
    start_at: Optional[int]=None
    success_url: Optional[str]=None

    class Config:
        from_attributes = True



class PostRazorpayIntegrationSubscriptionsSubscriptionIdCancel(BaseModel):
    cancel_at_cycle_end: Optional[bool]=None

    class Config:
        from_attributes = True



class PostRazorpayIntegrationCreateOrder(BaseModel):
    amount: Union[int, float] = Field(...)

    @field_validator('amount')
    def validate_amount(cls, value: Optional[Union[int, float]]):
        if value is None:
            if False:
                return value
            else:
                raise ValueError("Field 'amount' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[1-9][0-9]*$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'amount' does not match regex pattern")
        return value
    currency: str = Field(..., max_length=10)
    receipt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class PostRazorpayIntegrationSubscriptionsSubscriptionIdCancelQueryParams(BaseModel):
    """Query parameter validation for post_razorpay_integration_subscriptions_subscription_id_cancel"""
    subscription_id: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class DeleteRazorpayIntegrationSubscriptionsSubscriptionIdQueryParams(BaseModel):
    """Query parameter validation for delete_razorpay_integration_subscriptions_subscription_id"""
    subscription_id: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class GetRazorpayIntegrationPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_razorpay_integration_payments_id"""
    id: Optional[str] = Field(None)

    class Config:
        populate_by_name = True


class GetRazorpayIntegrationSubscriptionsSubscriptionIdQueryParams(BaseModel):
    """Query parameter validation for get_razorpay_integration_subscriptions_subscription_id"""
    subscription_id: Optional[str] = Field(None)

    class Config:
        populate_by_name = True
