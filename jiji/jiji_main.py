from playwright.sync_api import sync_playwright
from playwright.sync_api import TimeoutError

import time
import pandas as pd
URL='https://jiji.co.ke/'
class Jiji():
  def __init__(self):
    self.leads=[]
    self.playwright=sync_playwright().start()
    self.browser=self.playwright.chromium.launch(headless=False)
    self.context=self.browser.new_context(storage_state="jiji_session.json",viewport={"width": 1280, "height": 720},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/114.0.0.0 Safari/537.36",
            locale="en-US",
            timezone_id="Africa/Nairobi")
    self.page=self.context.new_page()
    self.page.goto(URL, wait_until='domcontentloaded',timeout=60000)
    if self.page.locator('text="Sign in"').is_visible():
      print("⚠️ Session might have expired. Please re-run save_session.py")
    else:
      print("✅ Logged in successfully! You can scrape now.")
  #def session_save(self):
   #  with sync_playwright() as p:
  #      browser = p.chromium.launch(headless=False)
    #    context = browser.new_context()
     #   page = context.new_page()
    
        # Go to Jiji homepage
      #  page.goto("https://jiji.co.ke/",wait_until='domcontentloaded',timeout=60000)
    
        # Click the Sign In button
       # page.wait_for_selector('text="Sign in"', timeout=10000)
        #page.click('text="Sign in"')
    
   #     print("Sign In modal should be open. Please complete the login manually.")
    #    input("Press Enter here after you have logged in successfully.")
    
        # Save session
     #   context.storage_state(path="jiji_session.json")
      #  print("✅ Session saved to jiji_session.json")
    
         
  def perform_search_conditions(self, query):
    #button=self.page.get_by_role('button',name='All Kenya')
    #button.wait_for(timeout=10000)
    #button.hover()
    #button.click(force=True)
    
    
    #conditon=self.page.locator('span.qa-b-region-item__name', has_text='Nairobi')
    #conditon.wait_for(timeout=10000)
    #conditon.click()
    
    input_field=self.page.get_by_placeholder('I am looking for...')
    input_field.wait_for()
    input_field.fill(query)
    input_field.press('Enter')
    time.sleep(5)
  
  def set_filters(self):
    county=self.page.wait_for_selector('.qa-choose-location',state='visible')
    county.click()
    self.page.wait_for_selector('.qa-b-region-item__name',timeout=50000)

    region_items=self.page.query_selector_all('.qa-b-region-item__name')

    for region in region_items:
      if "Nairobi" in region.inner_text():
        region.click()
        break

    

   # 1. Click Nairobi
    self.page.wait_for_selector('.qa-b-region-item__name', timeout=5000)
    for region in self.page.query_selector_all('.qa-b-region-item__name'):
      if "Nairobi" in region.inner_text():
        region.click()
        break

# 2. Wait explicitly for "All Nairobi" to be available in DOM
    self.page.wait_for_selector("text=All Nairobi", timeout=5000)

# 3. Click "All Nairobi" once it’s rendered
    self.page.click("text=All Nairobi")

    recency=self.page.locator('.b-adverts-nav__sort-group__element', has_text="Recommended")
    recency.click()

    self.page.wait_for_selector("text=Newest first")
    self.page.click("text=Newest first")

    self.page.wait_for_selector("text=Any time")
    self.page.click("text=Any time")

    time_set=self.page.locator('.qa-sort-by-time-day')
    time_set.click()

    self.page.locator(".b-adverts-listing-change-view__icon").nth(1).click()
    time.sleep(10)
  def scroll(self):
    previous_count=0
    max_scrolls=20

    listings=self.page.locator(".b-list-advert__item-wrapper")
    for i in range(max_scrolls):
      self.page.mouse.wheel(0,5000)
      self.page.wait_for_timeout(2000)
      current_count=listings.count()
      print(f'found {current_count} listings')
      if current_count==previous_count:
        print("no new listings found")
        break
      previous_count=current_count
      print(f"found {current_count} total listings")

  def get_links(self):
    links=[]
    base_URL=URL
    listings=self.page.locator(".b-list-advert__item-wrapper a.b-list-advert-base")
    count=listings.count()
    for i in range(count):
      href=listings.nth(i).get_attribute("href")
      
      if href:
        #href=href.split("?")[0]
        full_link='https://jiji.co.ke'+href.split("?")[0]
        links.append(full_link)
    print(f"found {len(links)} listings")
    return links


  def scrape_data(self, links):
    for i, link in enumerate(links):
        print(f"🔍 Scraping ({i+1}/{len(links)}): {link}")
        try:
            location = self.page.locator("span.b-list-advert__region__text").first.text_content().strip()
        except:
            location = ""
        try:
          self.page.goto(link,wait_until='domcontentloaded',timeout=30000)
        except TimeoutError:
           print("timeout reached, skipping page")
           continue
        try:
           self.page.wait_for_selector("text=text=404 - oops!", timeout=3000)
           print("error 404 found, skipping page!")
           continue
        except:
           pass

        try:
            title = self.page.locator("div.b-advert-title-inner.qa-advert-title.b-advert-title-inner--h1").text_content().strip()
        except:
            title = ""

        try:
            seller_name = self.page.locator("div.b-seller-block__name").text_content().strip()
        except:
            seller_name = ""

        try:
            price = self.page.locator("span.qa-advert-price-view-value").text_content().strip()
        except:
            price = ""

        

        # Click "Show contact"
        try:
            self.page.click("text=Show contact", timeout=3000)
        except:
            pass  # continue without phone

        try:
            self.page.wait_for_selector("span.qa-show-contact-phone", timeout=3000)
            phone_number = self.page.locator("span.qa-show-contact-phone").text_content().strip()
        except:
            try:
                phone_element = self.page.locator("div.b-show-contacts-popover-item__phone")
                phone_numbers = [num.strip() for num in phone_element.all_text_contents() if num.strip()]
                phone_number = "|".join(set(phone_numbers)) if phone_numbers else ""
            except:
                phone_number = ""

        try:
            descriptions_element = self.page.locator(".b-advert-icon-attribute span").all_text_contents()
            descriptions = "|".join(descriptions_element)
        except:
            descriptions = ""

        self.leads.append({
            "Title": title,
            "Seller_name": seller_name,
            "Price": price,
            "Phone_number": phone_number,
            "Location": location,
            "Description": descriptions,
            "Link": link
        })
        df=pd.DataFrame(self.leads)
        filename='jiji_leads3.xlsx'
        df.to_excel(filename, index=False)
        print(f"{len(self.leads)}leads found and saved in {filename}")
    
    
  def close(self):
    self.page.close()
    self.browser.close()
    self.playwright.stop()
    
  