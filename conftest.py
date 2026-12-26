import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser():
    playwright= sync_playwright().start()
    browser = playwright.chromium.launch(headless= False)
    yield browser
    # browser.close()
    # playwright.stop()

# Single-user fixture
@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context()
    page = context.new_page()

    yield page

    # context.close()

# Multi user

@pytest.fixture(scope="function")
def user_sessions(browser):
    context1= browser.new_context()
    context2 = browser.new_context()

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