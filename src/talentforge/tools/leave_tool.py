from dataclasses import dataclass
from enum import Enum
from typing import Optional

from .base_tool import BaseTool

class LeaveType(str, Enum):
    CASUAL = "casual"
    PAID = "paid"
    MATERNITY = "maternity"
    SICK = "sick"
    EARNED = "earned"
    PATERNITY = "paternity"
    UNPAID = "unpaid"

@dataclass
class LeaveBalance:
    casual: int
    paid: int
    maternity: int
    sick: int
    earned: int
    paternity: int
    unpaid: int

LEAVE_DB = {
    "EMP001": LeaveBalance(
        casual=5,
        paid=10,
        maternity=0,
        sick=8,
        earned=15,
        paternity=0,
        unpaid=0,
    ),
    "EMP002": LeaveBalance(
        casual=3,
        paid=8,
        maternity=180,
        sick=5,
        earned=10,
        paternity=0,
        unpaid=2,
    ),
    "EMP003": LeaveBalance(
        casual=7,
        paid=12,
        maternity=0,
        sick=10,
        earned=20,
        paternity=0,
        unpaid=1,
    ),
    "EMP004": LeaveBalance(
        casual=4,
        paid=9,
        maternity=180,
        sick=6,
        earned=12,
        paternity=0,
        unpaid=0,
    ),
    "EMP005": LeaveBalance(
        casual=6,
        paid=11,
        maternity=0,
        sick=7,
        earned=18,
        paternity=0,
        unpaid=0,
    )
}

class LeaveTool(BaseTool):
    """Business operations for employee leave."""

    SUPPORTED_ACTIONS = {
        "get_leave_balance": ("get_leave_balance", ["employee_id"]),
        "get_leave_by_type": ("get_leave_by_type", ["employee_id", "leave_type"]),
        "get_total_leave_balance": ("get_total_leave_balance", ["employee_id"]),
        "can_apply_leave": ("can_apply_leave", ["employee_id", "leave_type", "days"]),
        "apply_leave": ("apply_leave", ["employee_id", "leave_type", "days"]),
    }
    def get_leave_balance(self, employee_id: str) -> Optional[LeaveBalance]:
        if employee_id not in LEAVE_DB:
            return None
        return LEAVE_DB.get(employee_id)

    def get_leave_by_type(
        self,
        employee_id: str,
        leave_type: LeaveType,
    ) -> Optional[int]:
        balance = self.get_leave_balance(employee_id)

        if balance is None:
            return None

        return getattr(balance, leave_type.value)

    def get_total_leave_balance(self, employee_id: str) -> Optional[int]:
        balance = self.get_leave_balance(employee_id)

        if balance is None:
            return None
        
        return (
            balance.casual
            + balance.paid
            + balance.maternity
            + balance.sick
            + balance.earned
            + balance.paternity
            + balance.unpaid
        )

    def can_apply_leave(
        self,
        employee_id: str,
        leave_type: LeaveType,
        days: int,
    ) -> bool:

        available = self.get_leave_by_type(employee_id, leave_type)

        if available is None:
            return False

        return available >= days

    def apply_leave(
        self,
        employee_id: str,
        leave_type: LeaveType,
        days: int,
    ) -> bool:

        if not self.can_apply_leave(employee_id, leave_type, days):
            return False

        balance = self.get_leave_balance(employee_id)

        current = getattr(balance, leave_type.value)

        setattr(balance, leave_type.value, current - days)

        return True