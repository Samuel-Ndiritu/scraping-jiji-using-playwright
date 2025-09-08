from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    
    # Go to Jiji homepage
    page.goto("https://jiji.co.ke/",wait_until='domcontentloaded',timeout=60000)
    
    # Click the Sign In button
    page.wait_for_selector('text="Sign in"', timeout=10000)
    page.click('text="Sign in"')
    
    print("Sign In modal should be open. Please complete the login manually.")
    input("Press Enter here after you have logged in successfully.")
    
    # Save session
    context.storage_state(path="jiji_session.json")
    print("✅ Session saved to jiji_session.json")
    
    browser.close()
