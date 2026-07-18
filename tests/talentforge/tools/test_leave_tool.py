from talentforge.tools.leave_tool import (
    LeaveTool,
    LeaveType,
)

def test_get_leave_balance():
    tool = LeaveTool()

    balance = tool.get_leave_balance("EMP001")

    assert balance is not None
    assert balance.casual == 5
    assert balance.earned == 15


def test_get_leave_by_type():
    tool = LeaveTool()

    sick = tool.get_leave_by_type(
        "EMP005",
        LeaveType.SICK,
    )

    assert sick == 7


def test_total_leave_balance():
    tool = LeaveTool()

    total = tool.get_total_leave_balance("EMP003")

    assert total == 50
    # 7+12+0+10+20+0+1


def test_can_apply_leave_success():
    tool = LeaveTool()

    assert tool.can_apply_leave(
        "EMP002",
        LeaveType.UNPAID,
        2,
    )


def test_can_apply_leave_failure():
    tool = LeaveTool()

    assert not tool.can_apply_leave(
        "EMP004",
        LeaveType.MATERNITY,
        200,
    )


def test_apply_leave_success():
    tool = LeaveTool()

    success = tool.apply_leave(
        "EMP001",
        LeaveType.CASUAL,
        2,
    )

    assert success

    remaining = tool.get_leave_by_type(
        "EMP001",
        LeaveType.CASUAL,
    )

    assert remaining == 3


def test_apply_leave_failure():
    tool = LeaveTool()

    success = tool.apply_leave(
        "EMP001",
        LeaveType.PATERNITY,
        5,
    )

    assert not success


def test_unknown_employee():
    tool = LeaveTool()

    assert tool.get_leave_balance("EMP999") is None
    assert tool.get_total_leave_balance("EMP999") is None
    assert not tool.can_apply_leave(
        "EMP999",
        LeaveType.CASUAL,
        1,
    )