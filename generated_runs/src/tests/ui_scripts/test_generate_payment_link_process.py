# USER_STORY: Given I navigate to "https://pilot.surepay.ndml.in/merchant-online/#/login" And I enter "Hony" in "User Id" field And I enter "Vaish@1234" in "Password" field And I wait for captcha to be entered manually And I click on "Sign In" button Then I verify "Transactions" is displayed in Home Page When I click on "Generate Payment Link" option And I select "Clothes" in "Service id" And I click on "GENERATE WEBFORM" button Then I verify "Add Form" is displayed When I enter "1000" in "Amount" field And I enter "manoj" in "Payment For" field And I enter "manojmanu3318@gmail.com" in "Email" field And I enter "9087678987" in "Mobile" field And I enter "Payment" in "Notes" field And I click on "Calendar" icon And I click "30" in the calendar popup And I click on "Generate Link" button

import pytest

from playwright.sync_api import sync_playwright, expect

import json

from pathlib import Path

from lib.smart_ai import patch_page_with_smartai

from pages.ndml1_page_methods import *

from pages.ndml2_page_methods import *

from pages.ndml3_page_methods import *

@pytest.mark.regression
def test_TS_001_TC_001_test_generate_payment_link_process_positive(page):
    page.goto("https://pilot.surepay.ndml.in/merchant-online/#/login")
    enter_username(page, "Hony")
    enter_password(page, "Vaish@1234")
    _wait_for_captcha(page)
    click_sign_in(page)
    expect(page.get_by_text("Transactions", exact=True).first).to_be_visible()
    click_generate_payment_link(page)
    select_service_id(page, "Clothes")
    click_generate_webform(page)
    expect(page.get_by_text("Add Form", exact=True).first).to_be_visible()
    enter_amount(page, "1000")
    enter_payment_for(page, "manoj")
    enter_email(page, "manojmanu3318@gmail.com")
    enter_mobile(page, "9087678987")
    enter_notes(page, "Payment")
    click_icon(page, "Calendar")
    click_button(page, "30")
    click_generate_link(page)


@pytest.mark.functional
def test_TS_001_TC_002_test_generate_payment_link_process_negative(page):
    page.goto("https://pilot.surepay.ndml.in/merchant-online/#/login")
    enter_username(page, "InvalidUser")
    enter_password(page, "WrongPassword")
    _wait_for_captcha(page)
    click_sign_in(page)
    expect(page.get_by_text("Invalid credentials", exact=True).first).to_be_visible()


@pytest.mark.functional
def test_TS_001_TC_003_test_generate_payment_link_process_edge(page):
    page.goto("https://pilot.surepay.ndml.in/merchant-online/#/login")
    enter_username(page, "Hony")
    enter_password(page, "Vaish@1234")
    _wait_for_captcha(page)
    click_sign_in(page)
    expect(page.get_by_text("Transactions", exact=True).first).to_be_visible()
    click_generate_payment_link(page)
    select_service_id(page, "Clothes")
    click_generate_webform(page)
    expect(page.get_by_text("Add Form", exact=True).first).to_be_visible()
    enter_amount(page, "9999999999")  # Edge case with large amount
    enter_payment_for(page, "manoj")
    enter_email(page, "manojmanu3318@gmail.com")
    enter_mobile(page, "9087678987")
    enter_notes(page, "Payment")
    click_icon(page, "Calendar")
    click_button(page, "30")
    click_generate_link(page)
