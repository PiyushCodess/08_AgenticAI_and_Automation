import datetime
import os
import schedule
import time

from google.oauth2 import service_account
from googleapiclient.discovery import build

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate


SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
SERVICE_ACCOUNT_FILE = "service_account.json" 

def authenticate_google_calendar():
    """Authenticate with Google Calendar using Service Account."""
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES
    )
    service = build("calendar", "v3", credentials=creds)
    return service

def get_upcoming_events(service, max_results=5):
    """Fetch upcoming Google Calendar events."""
    now = datetime.datetime.utcnow().isoformat() + "Z"  
    events_result = service.events().list(
        calendarId="primary", timeMin=now,
        maxResults=max_results, singleEvents=True,
        orderBy="startTime"
    ).execute()
    return events_result.get("items", [])


def build_ai_agent():
    """Create LangChain agent with LLM for reminders."""
    llm = ChatGoogleGenerativeAI(model="gpt-4", temperature=0)
    prompt = PromptTemplate(
        input_variables=["events"],
        template="You are a meeting reminder assistant. Summarize the following calendar events and generate friendly reminders:\n\n{events}\n\nReminders:"
    )
    return LLMChain(llm=llm, prompt=prompt)

def meeting_reminder():
    service = authenticate_google_calendar()
    events = get_upcoming_events(service)

    if not events:
        print("No upcoming events found.")
        return

    event_list = []
    for event in events:
        start = event["start"].get("dateTime", event["start"].get("date"))
        event_list.append(f"{event['summary']} at {start}")

    agent = build_ai_agent()
    reminders = agent.run(events="\n".join(event_list))

    print("\n📅 Meeting Reminders:")
    print(reminders)

def run_scheduler():
    schedule.every(1).minutes.do(meeting_reminder) 
    print("Meeting Reminder Agent started... (Ctrl+C to stop)")
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    run_scheduler()
