from browser.launcher import launch_browser
from user_profile.loader import load_profile
from flow.controller import run_form_flow
from review.summary import generate_review_summary
from review.approval import wait_for_user_approval
from logger.app_logger import log_event

def main():
    # 1. Load user profile
    profile = load_profile()

    # 2. Launch browser
    page, browser = launch_browser(headless=False)

    # 3. Open job application form
    job_url = input("Paste job application URL: ")
    page.goto(job_url)

    # 4. Run full autofill flow (Steps 2 → 7)
    filled_fields = run_form_flow(page, profile)

    # 5. Review mode
    generate_review_summary(filled_fields)
    wait_for_user_approval()

    # 6. Final submission (explicit)
    confirm = input("Type YES to submit application: ")
    if confirm == "YES":
        print("Submit manually or allow final submit button click.")
    else:
        print("Submission cancelled.")

    # 7. Logging
    log_event({
        "job_url": job_url,
        "fields_filled": len(filled_fields),
        "final_submitted": confirm == "YES"
    })

    input("Press Enter to close browser...")
    browser.close()

if __name__ == "__main__":
    main()
