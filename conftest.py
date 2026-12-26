import pytest
from playwright.sync_api import expect, sync_playwright

# giva.co does not render products for the default "HeadlessChrome" user agent
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/161.0.0.0 Safari/537.36"
)

# Generous timeouts so the tests survive slow connections
TIMEOUT_MS = 90_000
expect.set_options(timeout=TIMEOUT_MS)


def new_context(browser):
    context = browser.new_context(user_agent=USER_AGENT)
    context.set_default_timeout(TIMEOUT_MS)
    return context

@pytest.fixture(scope="session")
def browser():
    playwright= sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    yield browser
    # browser.close()
    # playwright.stop()

# Single-user fixture
@pytest.fixture(scope="function")
def page(browser):
    context = new_context(browser)
    page = context.new_page()

    yield page

    # context.close()

# Multi user

@pytest.fixture(scope="function")
def user_sessions(browser):
    context1 = new_context(browser)
    context2 = new_context(browser)

    yield context1 , context2
    context1.close()
    context2.close()

@pytest.fixture(scope="function")
def user_pages(user_sessions):
    context1, context2 = user_sessions

    page1 = context1.new_page()
    page2 = context2.new_page()

    yield page1, page2

    page1.close()
    page2.close()