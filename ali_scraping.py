from playwright.sync_api import sync_playwright
import pandas as pd
from time import time

def scrape_alibaba():
    start = time()
    all_data = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://sourcing.alibaba.com/rfq/rfq_search_list.htm?country=AE&recently=Y")
        
        for _ in range(100):  # Scrape 100 pages
            
            page.wait_for_selector(".alife-bc-brh-rfq-list__row", timeout=5000)
            
            
            page_data = page.evaluate('''() => {
                return Array.from(document.querySelectorAll('.alife-bc-brh-rfq-list__row')).map(card => ({
                    title: card.querySelector('.brh-rfq-item__subject-link')?.innerText.trim(),
                    quantity: card.querySelector('.brh-rfq-item__quantity')?.innerText.trim(),
                    country: card.querySelector('.brh-rfq-item__country')?.innerText.trim(),
                    date: card.querySelector('.brh-rfq-item__publishtime')?.innerText.trim(),
                    link: card.querySelector('.brh-rfq-item__subject-link')?.href
                }));
            }''')
            
            all_data.extend(page_data)
            
            
            if page.is_visible("a.next:not(.disabled)"):
                page.evaluate('''() => {
                    document.querySelector('a.next:not(.disabled)').click();
                }''')
            else:
                break
        
        browser.close()
    
    pd.DataFrame(all_data).to_csv("alibaba_rfqs_playwright.csv", index=False)
    print(f"✅ Scraped {len(all_data)} RFQs in {time()-start:.2f} seconds!")

scrape_alibaba()