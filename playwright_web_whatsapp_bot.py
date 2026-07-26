import os
import json
import random
import pandas as pd
from datetime import datetime
from playwright.sync_api import sync_playwright

# Create folders
os.makedirs("screenshots", exist_ok=True)
os.makedirs("extracted_messages", exist_ok=True)

# report data
json_report_data = []
excel_report_data = []
today = datetime.now().strftime("%Y-%m-%d")

print("Step 1: Launch Browser")

with sync_playwright() as p:
    # create a persistent context to save the login session
    context = p.chromium.launch_persistent_context(
    user_data_dir="whatsapp_profile",
    headless=False,
)

    page = context.new_page()
    page.goto("https://web.whatsapp.com")

    # Only for the first time login, you need to scan the QR code. After that, the session will be saved in the "whatsapp_profile" folder.
    print("Step 2: Scan QR Code")
    page.wait_for_selector("div[aria-label='Chat list']", timeout=120000)
    print("Login Successful!")

    print("Step 3: Read Contacts")
    contacts = pd.read_excel("contacts.xlsx")

    print("Step 4: Process every contact")
    for index, row in contacts.iterrows():

        name = str(row["Name"])
        phone = str(row["Phone"])
        message = str(row["Message"]).replace("{name}", name)

        print(f"\nProcessing: {name}")

        try:

            print("Step 5: Searching contact...")
            search_box = page.get_by_label("Search or start a new chat")
            search_box.click()

            # Clear previous search
            search_box.press("Control+A")
            search_box.press("Backspace")

            search_box.fill(phone)
            page.wait_for_timeout(2000)
            page.keyboard.press("Enter")
            page.wait_for_timeout(3000)

            # Message Box
            print("Step 6: Finding message box...")
            message_box = page.get_by_role("textbox").last
            message_box.click()
            message_box.fill(message)
            page.keyboard.press("Enter")
            print("Message Sent")
            page.wait_for_timeout(random.randint(2000, 5000))

            # Screenshot
            page.screenshot(
                path=f"screenshots/{name}.png"
            )

            # Last 3 Messages
            print("Step 7: Extracting messages...")
            texts = page.locator(".selectable-text")
            count = texts.count()
            print("Total text elements:", count)

            extracted = []

            # Get the last 3 text elements
            for i in range(max(0, count - 4), count):
                try:
                    text = texts.nth(i).inner_text().strip()
                    if text:
                        extracted.append(text)
                except Exception as e:
                    print(e)

            print("Extracted:", extracted)

            json_report_data.append({
                "Name": name,
                "Phone": phone,
                "Status": "Success",
                "Message": message,
                "Screenshot": f"screenshots/{name}.png",
                "Last 3 Messages": extracted
            })

            excel_report_data.append({
                "Name": name,
                "Phone": phone,
                "Status": "Success",
                "Last 3 Messages": extracted
            })

        except Exception as e:
            print(f"Failed for {name}")
            print(e)

            json_report_data.append({
                "Name": name,
                "Phone": phone,
                "Status": "Failed",
                "Message": message,
                "Screenshot": "",
                "Last 3 Messages": [],
                "Error": str(e)
            })

            excel_report_data.append({
                "Name": name,
                "Phone": phone,
                "Status": "Failed",
                "Last 3 Messages": []
            })
    print("\nStep 8: Generating Reports...")

    json_file = f"whatsapp_report_{today}.json"

    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(
            json_report_data,
            f,
            indent=4,
            ensure_ascii=False
        )

    excel_file = f"whatsapp_report_{today}.xlsx"

    pd.DataFrame(excel_report_data).to_excel(
        excel_file,
        index=False
    )

    print(f"JSON Report : {json_file}")
    print(f"Excel Report: {excel_file}")

    context.close()