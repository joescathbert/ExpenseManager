from app import app
from flask import request
from db_services import add_salary_to_db, update_salary_in_db, get_all_salaries_from_db, get_salary_from_db_by_year_month, delete_salary_from_db_by_year_month

@app.route('/api/add_salary', methods=['POST'])
def add_salary():
    try:
        post_data = request.get_json()
        response = add_salary_to_db(salary_data=post_data)
        return response

    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/api/update_salary', methods=['POST'])
def update_salary():
    try:
        post_data = request.get_json()
        response = update_salary_in_db(salary_data=post_data)
        return response

    except Exception as e:
        return{'status': 'error', 'message': str(e)}

@app.route('/api/get_salaries', methods=['GET'])
def get_salaries():
    try:
        response = get_all_salaries_from_db()
        return response

    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/api/get_salary', methods=['GET'])
def get_salary():
    try:
        year = request.args.get('year')
        month = request.args.get('month')
        response = get_salary_from_db_by_year_month(year, month)
        return response

    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.route('/api/delete_salary', methods=['GET'])
def delete_salary():
    try:
        year = request.args.get('year')
        month = request.args.get('month')
        response = delete_salary_from_db_by_year_month(year, month)
        return response

    except Exception as e:
        return {'status': 'error', 'message': str(e)}
