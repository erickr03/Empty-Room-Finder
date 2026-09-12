from playwright.sync_api import sync_playwright
from subjects import get_subjects
import os


subjects = get_subjects()

os.makedirs("raw_data", exist_ok=True)

failed=[]

with sync_playwright() as p:
    #open browser, False means browser is not Not hidden

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://generalssb-prod.ec.njit.edu/BannerExtensibility/customPage/page/stuRegCrseSched")

    for subject in subjects:
        print(f"Currently downloading: {subject}")
        try:
            #include exact to avoid LIT, IT issue
            page.get_by_role("link", name=subject, exact=True).click()


            with page.expect_download() as download_info:
                page.get_by_role("button", name="Export as Excel").click()

            download = download_info.value
            download.save_as(f"raw_data/{subject}.csv")
            print(f"Downloaded {subject}.csv success")
        except Exception as e:
            print(f"failed to download {subject}")
            print(f"  {e}")
            failed.append(subject)

    browser.close()

print("\nFinished Downloading CSVs")
print(f"{len(subjects) - len(failed)} downloaded")
print(f"{len(failed)} failed to download")

if failed:
    print("\nSubjects that failed")
    for subject in failed:
        print(f"{subject} failed")