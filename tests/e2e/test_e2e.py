
import uuid

import pytest
from playwright.sync_api import expect


def unique_email():
    return f"test_{uuid.uuid4().hex[:12]}@example.com"


def register_user(page, base_url, email, password="TestPassword123"):
    page.goto(f"{base_url}/register")
    page.locator("#email").fill(email)
    page.locator("#password").fill(password)
    page.locator("#confirm-password").fill(password)
    page.locator("#register-form button[type='submit']").click()

    expect(page.locator("#success-message")).to_have_text(
        "Registration successful!"
    )


def login_user(page, base_url, email, password="TestPassword123"):
    page.goto(f"{base_url}/login")
    page.locator("#email").fill(email)
    page.locator("#password").fill(password)
    page.locator("#login-form button[type='submit']").click()

    expect(page.locator("#success-message")).to_have_text(
        "Login successful!"
    )


@pytest.mark.e2e
def test_hello_world(auth_page, live_server):
    """Verify that an unauthenticated visitor is directed to log in."""
    auth_page.goto(live_server)

    expect(auth_page).to_have_url(f"{live_server}/login")
    expect(auth_page.locator("h1")).to_have_text("Log in")


@pytest.mark.e2e
def test_calculator_add(auth_page, live_server):
    """Register, log in, and add a calculation."""
    email = unique_email()
    register_user(auth_page, live_server, email)
    login_user(auth_page, live_server, email)

    auth_page.goto(live_server)
    expect(auth_page.locator("h1")).to_have_text("My Calculations")

    auth_page.locator("#a").fill("10")
    auth_page.locator("#b").fill("5")
    auth_page.locator("#type").select_option("Add")
    auth_page.locator("#save-button").click()

    auth_page.locator("#save-button").click()

    auth_page.wait_for_timeout(1000)
    print("SUCCESS MESSAGE:", auth_page.locator("#success-message").inner_text())
    print("ERROR MESSAGE:", auth_page.locator("#error-message").inner_text())

    expect(auth_page.locator("#success-message")).to_have_text(
    "Calculation added successfully."
)
    expect(auth_page.locator("#calculations-body")).to_contain_text("15")


@pytest.mark.e2e
def test_calculation_statistics(auth_page, live_server):
    """Verify calculation statistics update after creating calculations."""
    email = unique_email()
    register_user(auth_page, live_server, email)
    login_user(auth_page, live_server, email)

    auth_page.goto(live_server)
    expect(auth_page.locator("#total-calculations")).to_have_text("0")

    auth_page.locator("#a").fill("10")
    auth_page.locator("#b").fill("5")
    auth_page.locator("#type").select_option("Add")
    auth_page.locator("#save-button").click()

    expect(auth_page.locator("#success-message")).to_have_text(
        "Calculation added successfully."
    )
    expect(auth_page.locator("#total-calculations")).to_have_text("1")
    expect(auth_page.locator("#average-a")).to_have_text("10.00")
    expect(auth_page.locator("#average-b")).to_have_text("5.00")
    expect(auth_page.locator("#average-result")).to_have_text("15.00")

    auth_page.locator("#a").fill("20")
    auth_page.locator("#b").fill("10")
    auth_page.locator("#type").select_option("Sub")
    auth_page.locator("#save-button").click()

    expect(auth_page.locator("#total-calculations")).to_have_text("2")
    expect(auth_page.locator("#average-a")).to_have_text("15.00")
    expect(auth_page.locator("#average-b")).to_have_text("7.50")
    expect(auth_page.locator("#average-result")).to_have_text("12.50")


@pytest.mark.e2e
def test_calculation_operation_filter(auth_page, live_server):
    """Verify calculation history can be filtered by operation."""
    email = unique_email()
    register_user(auth_page, live_server, email)
    login_user(auth_page, live_server, email)

    auth_page.goto(live_server)

    # Create an addition calculation.
    auth_page.locator("#a").fill("10")
    auth_page.locator("#b").fill("5")
    auth_page.locator("#type").select_option("Add")
    auth_page.locator("#save-button").click()

    expect(auth_page.locator("#success-message")).to_have_text(
        "Calculation added successfully."
    )

    # Create a subtraction calculation.
    auth_page.locator("#a").fill("20")
    auth_page.locator("#b").fill("10")
    auth_page.locator("#type").select_option("Sub")
    auth_page.locator("#save-button").click()

    # Verify both calculations appear initially.
    rows = auth_page.locator("#calculations-body tr")
    expect(rows).to_have_count(2)

    # Filter to addition only.
    auth_page.locator("#operation-filter").select_option("Add")
    expect(rows).to_have_count(1)
    expect(rows.first).to_contain_text("Addition")
    expect(rows.first).to_contain_text("15")

    # Filter to subtraction only.
    auth_page.locator("#operation-filter").select_option("Sub")
    expect(rows).to_have_count(1)
    expect(rows.first).to_contain_text("Subtraction")
    expect(rows.first).to_contain_text("10")

    # Restore all calculations.
    auth_page.locator("#operation-filter").select_option("all")
    expect(rows).to_have_count(2)

    # Verify the empty-results message.
    auth_page.locator("#operation-filter").select_option("Multiply")
    expect(rows).to_have_count(0)
    expect(auth_page.locator("#empty-message")).to_have_text(
        "No calculations found for this operation."
    )

@pytest.mark.e2e
def test_calculator_divide_by_zero(auth_page, live_server):
    """Verify that division by zero is rejected by the frontend."""
    email = unique_email()
    register_user(auth_page, live_server, email)
    login_user(auth_page, live_server, email)

    auth_page.goto(live_server)
    auth_page.locator("#a").fill("10")
    auth_page.locator("#b").fill("0")
    auth_page.locator("#type").select_option("Divide")
    auth_page.locator("#save-button").click()

    expect(auth_page.locator("#b-error")).to_have_text(
        "Cannot divide by zero."
    )
    expect(auth_page.locator("#calculations-body")).to_be_empty()