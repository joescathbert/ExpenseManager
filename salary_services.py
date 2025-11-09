from db_services import get_all_salaries_from_db
from CONSTANTS import EARNING_FIELDS, DEDUCTION_FIELDS

def format_inr(amount):
    """
    Convert a number to a string like: "₹ 1,234.56" or "-₹ 1,234.56".
    Accepts int/float or numeric strings; returns '₹ 0.00' for non-numeric input.
    """

    try:
        val = float(amount)
    except (TypeError, ValueError):
        return '₹ 0.00'
    s = f"{abs(val):,.2f}"
    return f"-₹ {s}" if val < 0 else f"₹ {s}"

def generate_salary_table_data():
    response = get_all_salaries_from_db()
    earning_headers = [{'label': label, 'sortable': False} for label in EARNING_FIELDS.values()]
    deduction_headers = [{'label': label, 'sortable': False} for label in DEDUCTION_FIELDS.values()]
    salary_headers = [{'label': 'Year - Month', 'sortable': True}] + earning_headers + deduction_headers + [{'label': 'Net Amount', 'sortable': False}]
    salaries = response['data']
    for each_salary in salaries:
        table_row = []
        table_row.append(f"{each_salary['year']}-{each_salary['month']}")
        for earning_key in EARNING_FIELDS.keys():
            table_row.append(each_salary['earnings'].get(earning_key, '₹ 0.00'))
        for deduction_key in DEDUCTION_FIELDS.keys():
            table_row.append(each_salary['deductions'].get(deduction_key, '₹ 0.00'))
        table_row.append(each_salary['net_amount'])
        each_salary['table_row'] = table_row

        each_salary['table_row'] = [
            format_inr(value) if isinstance(value, (int, float)) else value
            for value in each_salary['table_row']
        ]

    return salary_headers, salaries
