from flask_wtf import FlaskForm
from wtforms import DecimalField, SubmitField, SelectField, FormField
from wtforms import Form as WTForm
from wtforms.validators import NumberRange, ValidationError
from db_services import get_distinct_salaries_from_db

## Custom Validators
def validate_duplicate_salary(form, field):
    year = form.year.data
    month = form.month.data
    year_month = f"{year}-{month}"
    distinct_salaries =  get_distinct_salaries_from_db()
    if year_month in distinct_salaries['data']:
        raise ValidationError('Salary for this Year-Month already exists.')


## Forms

def make_earnings_form(earning_fields):
    # Build Earnings Sub Form Dynamically
    DynamicEarnings = type('DynamicEarningsForm', (WTForm,), {})
    for field_name, label in earning_fields.items():
        setattr(
            DynamicEarnings,
            field_name,
            DecimalField(label, places=2, default=0.0, validators=[NumberRange(min=0)])
        )

    # Total Earnings field
    setattr(
        DynamicEarnings,
        'total_earnings',
        DecimalField('Total Earnings', places=2, default=0.0, render_kw={'readonly': True}, validators=[NumberRange(min=0)])
    )

    return DynamicEarnings

def make_deductions_form(deduction_fields):
    # Build Deductions Sub Form Dynamically
    DynamicDeductions = type('DynamicDeductionsForm', (WTForm,), {})
    for field_name, label in deduction_fields.items():
        setattr(
            DynamicDeductions,
            field_name,
            DecimalField(label, places=2, default=0.0, validators=[NumberRange(min=0)])
        )

    # Total Deductions field
    setattr(
        DynamicDeductions,
        'total_deductions',
        DecimalField('Total Deductions', places=2, default=0.0, render_kw={'readonly': True}, validators=[NumberRange(min=0)])
    )

    return DynamicDeductions


def make_salary_form(earning_fields=None, deduction_fields=None):
    """
    Return a dynamic SalaryForm subclass whose `earnings` and `deductions`
    FormField attributes are built from the provided dicts:
      earning_fields: {'basic': 'Basic Pay', 'hra': 'HRA', ...}
      deduction_fields: {'pf': 'Provident Fund', ...}
    """
    earning_fields = earning_fields or {}
    deduction_fields = deduction_fields or {}

    DynamicEarnings = make_earnings_form(earning_fields=earning_fields)
    DynamicDeductions = make_deductions_form(deduction_fields=deduction_fields)

    years = [(str(y), str(y)) for y in range(2020, 2031)]
    months = [('01', 'January'), ('02', 'February'), ('03', 'March'), ('04', 'April'),
              ('05', 'May'), ('06', 'June'), ('07', 'July'), ('08', 'August'),
              ('09', 'September'), ('10', 'October'), ('11', 'November'), ('12', 'December')]

    # Create Dynamic SalaryForm
    attrs = {
        'year': SelectField('Year', choices=years),
        'month': SelectField('Month', choices=months),
        'net_amount': DecimalField('Net Amount', places=2, default=0.0, render_kw={'readonly': True}, validators=[NumberRange(min=0)]),
        'delete_submit': SubmitField('Delete Salary'),
        'submit': SubmitField('Add Salary'),
        'earnings': FormField(DynamicEarnings),
        'deductions': FormField(DynamicDeductions),
    }

    DynamicSalaryForm = type('DynamicSalaryForm', (FlaskForm,), attrs)

    return DynamicSalaryForm()
