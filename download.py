from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    #open browser, False means browser is not Not hidden
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://generalssb-prod.ec.njit.edu/BannerExtensibility/customPage/page/stuRegCrseSched")

    subject="IT"
    page.get_by_role("link", name=subject, exact=True).click()


    with page.expect_download() as download_info:
        page.get_by_role("button", name="Export as Excel").click()

    download = download_info.value
    download.save_as(f"{subject}.csv")

    input("Press Enter to close...")
    

    browser.close()
