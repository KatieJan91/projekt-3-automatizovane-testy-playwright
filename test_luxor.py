from playwright.sync_api import Page, sync_playwright
import pytest


@pytest.fixture
def page_luxor():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()
        page.goto("https://www.luxor.cz/")
        button = page.locator("button:has-text('Odmítnout')")
        button.click()
        yield page
        browser.close()


def test_luxor_cookies(page_luxor: Page):
    page_luxor.wait_for_timeout(1000)
    banner = page_luxor.locator("text=Ke knihám se hodí sušenky")
    assert banner.is_visible() == False


def test_luxor_vyhledavani(page_luxor: Page):
    search = page_luxor.locator("#js-search")
    search.click()
    search.fill("Harry Potter a Kámen mudrců")
    search.press("Enter")
    page_luxor.wait_for_load_state("networkidle")

    nadpis = page_luxor.locator("h1")
    assert nadpis.inner_text() == "Harry Potter a Kámen mudrců"

    kniha = page_luxor.locator("main >> a:has-text('Harry Potter a Kámen mudrců')").nth(0)
    assert kniha.is_visible() == True


def test_luxor_pridani_do_kosiku(page_luxor: Page):
    search = page_luxor.locator("#js-search")
    search.click()
    search.fill("Harry Potter a Kámen mudrců")
    search.press("Enter")
    page_luxor.wait_for_load_state("networkidle")

    kosik = page_luxor.locator("a.header-item__link[href='/kosik/obsah']")
    assert kosik.inner_text().split("\n")[0] == "0"

    tlacitko = page_luxor.locator("main >> button:has-text('Do košíku')").nth(0)
    tlacitko.click()

    potvrzeni = page_luxor.wait_for_selector("text=Do košíku jste přidali")
    assert potvrzeni.is_visible() == True
    assert kosik.inner_text().split("\n")[0] == "1"