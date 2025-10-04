from playwright.sync_api import Page, expect

def verify_test_generator(page: Page):
    """
    This test verifies that the Developer Dashboard's Test Generator UI
    works as expected.
    """
    # 1. Arrange: Go to the running application.
    page.goto("http://localhost:8000")

    # 2. Assert: Check that the main title is correct.
    expect(page.get_by_role("heading", name="Developer Dashboard")).to_be_visible()

    # 3. Act: Click on the "Test Generator" tab.
    test_generator_tab = page.get_by_role("button", name="Test Generator")
    test_generator_tab.click()

    # 4. Assert: Check that the Test Generator content is visible.
    expect(page.get_by_role("heading", name="Test Generator")).to_be_visible()

    # 5. Assert: Check that the component dropdown is populated.
    component_selector = page.get_by_role("combobox")
    # In this test, we'll check for "TestComponent.jsx" since it has no corresponding test file yet.
    # We assert that the option exists in the DOM, not that it's visible,
    # because dropdown options are not considered visible by Playwright.
    expect(component_selector.locator("option", has_text="TestComponent.jsx")).to_have_count(1)

    # 6. Act: Select the component from the dropdown.
    component_selector.select_option(label="TestComponent.jsx")

    # 7. Act: Click the "Generate Test Code" button.
    generate_button = page.get_by_role("button", name="Generate Test Code")
    generate_button.click()

    # 8. Assert: Check that the generated test code is displayed.
    generated_code_textarea = page.get_by_text("Copy this code and save it in a new file under `src/<ComponentName>.test.jsx`")
    expect(generated_code_textarea).to_be_visible()

    # 9. Screenshot: Capture the final result for visual verification.
    page.screenshot(path="jules-scratch/verification/test_generator_success.png")

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    verify_test_generator(page)
    browser.close()