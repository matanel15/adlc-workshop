from playwright.sync_api import Page, expect


def test_a_shopper_can_add_a_product_and_check_out(page: Page, base_url: str):
    page.goto(base_url)
    page.get_by_test_id("add-mug").click()
    expect(page.get_by_test_id("cart-total")).to_have_text("12.5")
    page.get_by_test_id("checkout-button").click()
    expect(page.get_by_test_id("message")).to_contain_text("Paid 12.5")
