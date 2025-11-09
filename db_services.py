import json
from CONSTANTS import SALARY_FIELDS
from decimal import Decimal

DATA_FILE = 'data.json'

def add_salary_to_db(salary_data):
    try:
        with open(DATA_FILE, 'r') as json_file:
            data = json.load(json_file)

        ## Clean Data
        salary_data = {k: float(v) if isinstance(v, Decimal) else v for k, v in salary_data.items() if k in SALARY_FIELDS}
        salary_data['earnings'] = {k: float(v) for k, v in salary_data['earnings'].items()}
        salary_data['deductions'] = {k: float(v) for k, v in salary_data['deductions'].items()}

        data['salaryList'].append(salary_data)

        with open(DATA_FILE, 'w') as json_file:
            json.dump(data, json_file, indent=4)

        return {'status': 'success', 'message': f'{salary_data["year"]}-{salary_data["month"]} Salary Added', 'data': salary_data}

    except Exception as e:
        return {'status': 'error', 'message': str(e), 'data': {}}

def update_salary_in_db(salary_data):
    try:
        with open(DATA_FILE, 'r') as json_file:
            data = json.load(json_file)

        ## Clean Data
        salary_data = {k: float(v) if isinstance(v, Decimal) else v for k, v in salary_data.items() if k in SALARY_FIELDS}
        salary_data['earnings'] = {k: float(v) for k, v in salary_data['earnings'].items()}
        salary_data['deductions'] = {k: float(v) for k, v in salary_data['deductions'].items()}

        for index, each_salary in enumerate(data['salaryList']):
            if each_salary['year'] == salary_data['year'] and each_salary['month'] == salary_data['month']:
                data['salaryList'][index] = salary_data
                break

        with open(DATA_FILE, 'w') as json_file:
            json.dump(data, json_file, indent=4)

        return {'status': 'success', 'message': f'{salary_data["year"]}-{salary_data["month"]} Salary Updated', 'data': salary_data}

    except Exception as e:
        return {'status': 'error', 'message': str(e), 'data': {}}

def get_salary_from_db_by_year_month(year, month):
    try:
        with open(DATA_FILE, 'r') as json_file:
            data =  json.load(json_file)

        for each_salary in data['salaryList']:
            if each_salary['year'] == year and each_salary['month'] == month:
                return {'status': 'success', 'message': f'{year}-{month} Salary Found', 'data': each_salary}

        return {'status': 'error', 'message': 'Salary Not Found', 'data': {}}

    except Exception as e:
        return {'status': 'error', 'message': str(e), 'data': {}}

def delete_salary_from_db_by_year_month(year, month):
    try:
        with open(DATA_FILE, 'r') as json_file:
            data =  json.load(json_file)

        salaryList = [each_salary for each_salary in data['salaryList'] if not (each_salary['year'] == year and each_salary['month'] == month)]

        data['salaryList'] = salaryList

        with open(DATA_FILE, 'w') as json_file:
            json.dump(data, json_file, indent=4)

        return {'status': 'success', 'message': f'{year}-{month} Salary Deleted', 'data': {}}

    except Exception as e:
        return {'status': 'error', 'message': str(e), 'data': {}}

def get_all_salaries_from_db():
    try:
        with open(DATA_FILE, 'r') as json_file:
            data = json.load(json_file)

        return {'status': 'success', 'message': 'Salaries Retrieved', 'data': data['salaryList']}

    except Exception as e:
        return {'status': 'error', 'message': str(e), 'data': []}

def get_distinct_salaries_from_db():
    try:
        with open(DATA_FILE, 'r') as json_file:
            data =  json.load(json_file)

        unique_salaries = list(set([f"{each_salary['year']}-{each_salary['month']}" for each_salary in data['salaryList']]))

        return {'status': 'success', 'message': 'Unique Salaries Retrieved', 'data': unique_salaries}

    except Exception as e:
        return {'status': 'error', 'message': str(e), 'data': []}
