from config import Config
from todoist_api_python.api import TodoistAPI


api = TodoistAPI(Config.TODOIST_API_KEY)

def get_projects_ids_and_names():
    try:
        projects = api.get_projects()
        for p in projects:
            print(p.id, p.name)
    except Exception as error:
        print(error)

def get_project_sections(project_id):
    try:
        sections = api.get_sections(project_id=project_id)
        print(sections)
    except Exception as error:
        print(error)