from app import app
from flask import render_template, request
from forms import make_salary_form
from db_services import add_salary_to_db, update_salary_in_db, delete_salary_from_db_by_year_month, get_distinct_salaries_from_db
from salary_services import generate_salary_table_data
from CONSTANTS import EARNING_FIELDS, DEDUCTION_FIELDS

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/salary', methods=['GET', 'POST'])
def salary():
    form = make_salary_form(earning_fields=EARNING_FIELDS,
        deduction_fields=DEDUCTION_FIELDS
    )

    print(form.data)
    if form.validate_on_submit():
        distinct_salaries =  get_distinct_salaries_from_db()
        action = request.form.get("submit_type")
        print(action)

        if action == 'submit':
            if f"{form.year.data}-{form.month.data}" in distinct_salaries['data']:
                response = update_salary_in_db(salary_data=form.data)
            else:
                response = add_salary_to_db(salary_data=form.data)

        if action == 'delete':
            response = delete_salary_from_db_by_year_month(year=form.year.data, month=form.month.data)

        print(response)

    salary_headers, salaries = generate_salary_table_data()

    return render_template('salary.html', form=form, salaries=salaries, salary_headers=salary_headers)
