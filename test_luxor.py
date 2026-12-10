from playwright.sync_api import Page, expect
import pytest


@pytest.fixture
def page_luxor(page: Page):
    page.goto("https://www.luxor.cz/")
    page.locator("#CybotCookiebotDialogBodyButtonDecline").click()
    yield page


def test_luxor_cookies(page_luxor: Page):
    banner = page_luxor.locator("text=Ke knihám se hodí sušenky")
    expect(banner).to_be_hidden()


def test_luxor_vyhledavani(page_luxor: Page):
    search = page_luxor.locator("#js-search")
    search.click()
    search.fill("Harry Potter a Kámen mudrců")
    search.press("Enter")
    page_luxor.wait_for_load_state("networkidle")

    nadpis = page_luxor.locator("h1")
    expect(nadpis).to_have_text("Harry Potter a Kámen mudrců")

    kniha = page_luxor.locator("main >> a:has-text('Harry Potter a Kámen mudrců')").nth(0)
    expect(kniha).to_be_visible()


def test_luxor_pridani_do_kosiku(page_luxor: Page):
    search = page_luxor.locator("#js-search")
    search.click()
    search.fill("Harry Potter a Kámen mudrců")
    search.press("Enter")
    page_luxor.wait_for_load_state("networkidle")

    kosik = page_luxor.locator("a.header-item__link[href='/kosik/obsah']")
    expect(kosik.locator(".header-item__count")).to_have_text("0")

    tlacitko = page_luxor.locator("main >> button:has-text('Do košíku')").nth(0)
    tlacitko.click()

    potvrzeni = page_luxor.locator("text=Do košíku jste přidali")
    expect(potvrzeni).to_be_visible()
    expect(kosik.locator(".header-item__count")).to_have_text("1")