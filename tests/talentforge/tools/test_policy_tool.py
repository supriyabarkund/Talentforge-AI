from talentforge.tools.policy_tool import PolicyTool

def test_get_policy_by_id():
    tool = PolicyTool()

    policy = tool.get_policy_by_id("POL001")

    assert policy is not None
    assert policy.title == "Leave Policy"


def test_get_policy_by_title():
    tool = PolicyTool()

    policy = tool.get_policy_by_title("Travel Policy")

    assert policy is not None
    assert policy.category == "Travel"


def test_get_policy_by_title_not_found():
    tool = PolicyTool()

    policy = tool.get_policy_by_title("Dress Code Policy")

    assert policy is None


def test_get_policies_by_category():
    tool = PolicyTool()

    policies = tool.get_policies_by_category("Leave")

    assert len(policies) == 3


def test_search_policy():
    tool = PolicyTool()

    policies = tool.search_policy("manager")

    assert len(policies) >= 2


def test_policy_exists():
    tool = PolicyTool()

    assert tool.policy_exists("Travel Policy")
    assert not tool.policy_exists("Office Food Policy")


def test_get_all_policies():
    tool = PolicyTool()

    policies = tool.get_all_policies()

    assert len(policies) == 7


def test_get_policy_description():
    tool = PolicyTool()

    description = tool.get_policy_description("Paternity Leave Policy")

    assert description is not None
    assert "15 days" in description


def test_get_policy_titles():
    tool = PolicyTool()

    titles = tool.get_policy_titles()

    assert "Leave Policy" in titles
    assert "Travel Policy" in titles
    assert "Data Backup and Retention Policy:" in titles