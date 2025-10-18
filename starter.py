# https://developer.todoist.com/rest/v2/#get-active-tasks
import datetime
from todoist_api_python.api import TodoistAPI
from config import Config



api = TodoistAPI(Config.TODOIST_API_KEY)

class Deal(object):
    """docstring for Deal"""
    def __init__(self, deal_id=None, name=None, email=None, phone=None, type=None):
        super(Deal, self).__init__()
        self.deal_id = deal_id
        self.name = name 
        self.email = email
        self.phone = phone
        self.type = type 
    def __repr__(self):
        return f"Deal(name={self.name}, email={self.email}, phone={self.phone}, type={self.type})"
        

rent_lead_todos = [
    'Consultation',
    'Send contract',
    'Send Renter Profile',
    'Send Steps to rent an apartment in Madrid',
    'Send case study',
    'Send how to get NIE',
    'Send furnished or unfurnished',
    'Send bank account',
    'reminder contract link',
    'do you still want to rent? + book appointment',
    'Contract review'
]

buy_lead_todos = [
    'Consultation',
    'Send contract',
    'Send Buyer Profile',
    'Send Cost of buying',
    'Send purchase example',
    'Send refurbishment in Madrid',
    'Send NIE',
    'Send bank account',
    'Send Schedule another call',
    'Explain service and deposit',
    'Send Negotiation in Madrid',
    'Contract Review'
]

buy_client_onboarding = [
    'Send email template outlining the next steps, planning first call, Review start of service checklist: profile, contract etc..',
    'Call Week 1 - Recap of their requirements.',
    'Email week 1 - send 5 flats for expectation management',
    'Call 2 - Review quality of their comments and live review of apartment',
    'Email 2 - key expectations about apartments in writing',
    'call & email 3 - putting 3 offers down, & how to decide',
    'call & email 4 - 2d recap of expectations. concept of "we buy the problem we are ok with"',
    'Intro Transaction Coordinator & Ask for VD !',
    'Intro Sabadell',
    'Check we got a Viewing day confirm',
    'Create profile and send to team. If mortgage, add to mortgages pipeline',
    'Send profile and ask to book video call. ask also for accountant',
    'call to explain list of papers you will ask for in the next weeks, ask for accountant and/or laywer. Send email after',
    'Confirm if there is mortgage or not, and accoutnant if not already',
    'Call to explain the need for deciding for SL now and intro to accountant',
    'If money not in €, Call To Introduce and why with template Pablo Manero of Currency direct & email',
    'Send email to introduce to GMT'
]





def get_tasks(project_id=None, section_id=None):
    try:
        tasks = api.get_tasks(project_id=project_id, section_id=section_id)
        for t in tasks:
            print(t.content)
    except Exception as error:
        print(error)

def create_task(parent_id=None):
    try:
        task = api.add_task(
            content="Buy Milk",
            project_id=Config.PROJECT_ID,
            section_id='150414687',
            parent_id=parent_id,
            labels=['active'],
            due_string="tomorrow at 12:00",
            due_lang="en",
        )
        print(task)
    except Exception as error:
        print(error)

def get_project_collaborators(project_id):
    try:
        collaborators = api.get_collaborators(project_id=project_id)
        print(collaborators)
    except Exception as error:
        print(error)

def create_sale_lead(deal):
    try:
        task = api.add_task(
            content="* {name}".format(name=deal.name),
            description="- Properties and Profile\n- Email: [{email}](mailto:{email})\n- Phone: {phone}".format(email=deal.email, phone=deal.phone),
            project_id=Config.PROJECT_ID,
            section_id=Config.SECTION_ID,
            labels=['active'],
            assignee_id=Config.ASSIGNEE_ID,
        )
        print(task)
    except Exception as error:
        print(error)
    deal.deal_id = task.id
    return deal


def create_sale_followups(deal):
    create_sale_lead(deal)
    if deal.type == 1:
        action_list = buy_lead_todos
    else:
        action_list = rent_lead_todos
    today = datetime.date.today()
    delay = 0
    due_date = today
    print(today)
    for i, t in enumerate(action_list):
        due_date += datetime.timedelta(days=delay)
        if due_date.weekday() > 4:
            weekend_buffer = 7 - due_date.weekday()
            due_date += datetime.timedelta(days=weekend_buffer)
        if i % 2 != 0:
            delay += 1
        print(due_date, t, '+Me')
        try:
            api.add_task(
                content=t,
                project_id=Config.PROJECT_ID,
                section_id=Config.SECTION_ID,
                parent_id=deal.deal_id,
                due_date=str(due_date),
                due_lang="en",
                assignee_id=Config.ASSIGNEE_ID,
            )
        except Exception as error:
            print(error)


def get_user_input():
    deal = Deal()
    deal.name = input('Lead Name: ')
    deal.email = input('Lead Email: ')
    deal.phone = input('Lead Phone: ')
    print('What type of lead is it?\n 1. Buyer \n 2. Renter\n')
    deal.type = int(input())
    return deal




deal = get_user_input()
create_sale_followups(deal)


