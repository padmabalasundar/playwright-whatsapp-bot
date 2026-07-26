# Playwright WhatsApp Chat Automation Bot

A Python automation project built using **Playwright** to automate WhatsApp Web interactions. The project demonstrates browser automation by reading contacts from an Excel file, searching for chats, sending personalized messages, capturing screenshots, extracting recent chat messages, and generating execution reports.

---

## Project Overview

This project automates repetitive WhatsApp Web tasks that are commonly performed manually.

The automation workflow includes:

- Launching WhatsApp Web
- Logging in using QR Code (or a saved browser profile)
- Reading contacts from an Excel file
- Searching for contacts
- Sending personalized messages
- Capturing chat screenshots
- Extracting the latest messages from the conversation
- Generating JSON and Excel execution reports

---

## Problem Statement

Sending the same message to multiple contacts and maintaining execution records is a repetitive and time-consuming task.

This project demonstrates how browser automation can:

- Reduce manual effort
- Improve consistency
- Automate repetitive communication workflows
- Generate execution reports automatically
- Showcase end-to-end browser automation using Playwright

---

## Features

- WhatsApp Web automation using Playwright
- Reads contacts from Excel
- Personalized message templates
- Automatic chat search
- Screenshot capture
- Extract latest chat messages
- JSON report generation
- Excel report generation
- Error handling for invalid contacts
- Supports multiple contacts in one execution

---

## Tech Stack

- Python 3.x
- Playwright
- Pandas
- OpenPyXL

---

# Project Structure

```
playwright-whatsapp-bot/
│
├── main.py
├── contacts.xlsx
├── requirements.txt
├── README.md
│
├── screenshots/
│   ├── Contact1.png
│   └── Contact2.png
│
├── whatsapp_profile/
│
├── whatsapp_report_YYYY-MM-DD.json
├── whatsapp_report_YYYY-MM-DD.xlsx
│
└── .gitignore
```

---

# Installation

## Clone the repository

```bash
git clone https://github.com/padmabalasundar/playwright-whatsapp-bot

cd playwright-whatsapp-bot
```

---

## Create a virtual environment

### Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Install Playwright browsers

```bash
playwright install
```

---

# Prepare Input File

Create a file named

```
contacts.xlsx
```

with the following format:

| Name | Phone | Message |
|------|-------|----------|
| John | 9876543210 | Hello {name}, Good Morning! |
| Alice | 9123456789 | Hi {name}, Hope you're doing well. |

The placeholder

```
{name}
```

will automatically be replaced with the contact name.

Example:

```
Hello John, Good Morning!
```

---

# Run the Project

```bash
python main.py
```

---

# Output

The project generates:

## Screenshots

```
screenshots/
```

One screenshot per processed chat.

Example

```
John.png
Alice.png
```

---

## JSON Report

```
whatsapp_report_YYYY-MM-DD.json
```

Contains:

- Contact Name
- Phone Number
- Status
- Personalized Message
- Screenshot Path
- Last Extracted Messages
- Error (if any)

---

## Excel Report

```
whatsapp_report_YYYY-MM-DD.xlsx
```

Contains a summary of execution.

Example

| Name | Phone | Status | Last 3 Messages
|------|-------|--------|----------------
| John | 9876543210 | Success | ['Message 1'. 'Message 2', 'Message 3']
| Alice | 9123456789 | Failed | ['Message 1'. 'Message 2', 'Message 3']

---

# Files to Add After Cloning

After cloning the repository, create the following files/folders locally before running the project:

```
contacts.xlsx
```

Optional (created automatically if missing)

```
screenshots/
```

```
whatsapp_profile/
```

Generated after execution

```
whatsapp_report_YYYY-MM-DD.json
```

```
whatsapp_report_YYYY-MM-DD.xlsx
```

---

## Future Improvements

- Send attachments
- Support scheduled messaging
- Logging framework
- Retry mechanism
- Docker support
- Configurable message templates
- Better reporting dashboard

---

## Disclaimer

This project is intended to demonstrate browser automation using Playwright. Users are responsible for ensuring their usage complies with the applicable terms of service and relevant policies of the platforms they automate.


## Author

**PadmaBalasundar** - Developed as a desktop automation project using Python, WhatsApp Web and Playwright.