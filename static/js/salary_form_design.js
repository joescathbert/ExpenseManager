const openBtn = document.getElementById('openFormBtn');
const modal = document.getElementById('salaryModal');
const backdrop = document.getElementById('salaryBackdrop');
const panel = document.getElementById('salaryPanel');
const closeBtn = document.getElementById('closeFormBtn');
const focusableSelector = 'a[href], area[href], input:not([disabled]), select:not([disabled]), textarea:not([disabled]), button:not([disabled]), [tabindex]:not([tabindex="-1"])';

let salaryForm = document.getElementById('salaryForm');
let monthField = document.getElementById('month');
let yearField = document.getElementById('year');
let earningsFields = Array.from(document.querySelectorAll('input[id^=earnings]'))
    .filter(n => n.id != 'earnings-total_earnings');
let totalEarningsField = document.getElementById('earnings-total_earnings');
let deductionsFields = Array.from(document.querySelectorAll('input[id^=deductions]'))
    .filter(n => n.id != 'deductions-total_deductions');
let totalDeductionsField = document.getElementById('deductions-total_deductions');
let netAmountField = document.getElementById('net_amount');
let submitBtn = document.getElementById('submit');
let deleteSalaryBtn = document.getElementById('delete_submit');

let salaryTableRows = document.querySelectorAll("#default-table tbody tr");

function updateTotalEarnings() {
    let total = 0.0;
    earningsFields.forEach(field => {
        let value = parseFloat(field.value);
        if (!isNaN(value)) {
            total += value;
        }
    })
    totalEarningsField.value = total.toFixed(2);
    updateNetAmount();
}

function updateTotalDeductions() {
    let total = 0.0;
    deductionsFields.forEach(field => {
        let value = parseFloat(field.value);
        if (!isNaN(value)) {
            total += value;
        }
    })
    totalDeductionsField.value = total.toFixed(2);
    updateNetAmount();
}

function updateNetAmount() {
    let totalEarnings = parseFloat(totalEarningsField.value) || 0.0;
    let totalDeductions = parseFloat(totalDeductionsField.value) || 0.0;

    let netAmount = totalEarnings - totalDeductions;

    netAmountField.value = netAmount.toFixed(2);
}

earningsFields.forEach(field => {
    field.addEventListener('input', updateTotalEarnings);
});

deductionsFields.forEach(field => {
    field.addEventListener('input', updateTotalDeductions);
});

function createHiddenInput(form, fieldName, fieldId, fieldValue) {
    let hiddenInput = document.createElement('input');
    hiddenInput.type = 'hidden';
    hiddenInput.name = fieldName;
    hiddenInput.id = fieldId;
    hiddenInput.value = fieldValue;
    form.appendChild(hiddenInput);
}

function removeHiddenInput(form, fieldId) {
    let hiddenInput = document.getElementById(fieldId);
    if (hiddenInput) {
        form.removeChild(hiddenInput);
    }
}

function setDatatoSalaryForm(salaryData) {
    // Month Field and Year Field
    monthField.value = salaryData.month;
    monthField.setAttribute('disabled', 'true');
    createHiddenInput(salaryForm, monthField.name, `hidden=${monthField.name}`, monthField.value);
    yearField.value = salaryData.year;
    yearField.setAttribute('disabled', 'true');
    createHiddenInput(salaryForm, yearField.name, `hidden=${yearField.name}`, yearField.value);

    // Earnings, Deductions, Net Amount
    earningsFields.forEach(field => {
        let key = field.id.replace('earnings-', '');
        field.value = salaryData.earnings.hasOwnProperty(key) ? salaryData.earnings[key] : '0.00'
    })
    totalEarningsField.value = salaryData.earnings.total_earnings;
    deductionsFields.forEach(field => {
        let key = field.id.replace('deductions-', '');
        field.value = salaryData.deductions.hasOwnProperty(key) ? salaryData.deductions[key] : '0.00'
    })
    totalDeductionsField.value = salaryData.deductions.total_deductions;
    netAmountField.value = salaryData.net_amount;

    // Submit Button
    submitBtn.value = "Update Salary";

    deleteSalaryBtn.style.display = 'inline-block';
}

function clearSalaryForm() {
    // Month Field and Year Field
    monthField.value = monthField.options[0].value;
    monthField.removeAttribute('disabled');
    removeHiddenInput(salaryForm, `hidden=${monthField.name}`);
    yearField.value = yearField.options[0].value;
    yearField.removeAttribute('disabled');
    removeHiddenInput(salaryForm, `hidden=${yearField.name}`);

    // Earnings, Deductions, Net Amount
    earningsFields.forEach(field => {
        field.value = '0.00'
    })
    totalEarningsField.value = '0.00';
    deductionsFields.forEach(field => {
        field.value = '0.00'
    })
    totalDeductionsField.value = '0.00';
    netAmountField.value = '0.00';

    // Submit Button
    submitBtn.value = "Add Salary";

    // Hide Delete Button
    deleteSalaryBtn.style.display = 'none';
}

function openModal() {
    modal.classList.remove('pointer-events-none');
    backdrop.classList.remove('pointer-events-none');
    backdrop.classList.remove('opacity-0'); backdrop.classList.add('opacity-100');
    panel.classList.remove('translate-y-4','scale-95','opacity-0');
    panel.classList.add('translate-y-0','scale-100','opacity-100');
    document.documentElement.style.overflow = 'hidden';
    document.body.style.overflow = 'hidden';
    // focus first form control
    const first = modal.querySelector('form').querySelector(focusableSelector);
    if (first) first.focus();
    // store previously focused element
    openModal._previousActive = document.activeElement;
    // start trapping focus
    document.addEventListener('focus', trapFocus, true);
}

function closeModal() {
    backdrop.classList.add('opacity-0'); backdrop.classList.remove('opacity-100');
    panel.classList.add('translate-y-4','scale-95','opacity-0');
    panel.classList.remove('translate-y-0','scale-100','opacity-100');
    setTimeout(() => {
      modal.classList.add('pointer-events-none');
      backdrop.classList.add('pointer-events-none');
      document.documentElement.style.overflow = '';
      document.body.style.overflow = '';
      // restore focus
      if (openModal._previousActive) openModal._previousActive.focus();
    }, 300);
    document.removeEventListener('focus', trapFocus, true);
}

function trapFocus(e) {
    if (!modal.contains(e.target)) {
        // redirect focus back to first focusable inside modal
        const focusable = modal.querySelectorAll(focusableSelector);
        if (focusable.length) focusable[0].focus();
        e.stopPropagation();
    }
}

function submitForm(action) {
    // Create a hidden input to carry the action
    createHiddenInput(salaryForm, "submit_type", "submit_type", action)

    createHiddenInput(salaryForm, monthField);
    createHiddenInput(salaryForm, yearField);

    salaryForm.submit();
}

// keyboard and click handlers
openBtn && openBtn.addEventListener('click', () => {
    clearSalaryForm();
    openModal();
});
closeBtn && closeBtn.addEventListener('click', () => {
    closeModal();
    // clearSalaryForm();
});
backdrop && backdrop.addEventListener('click', () => {
    closeModal();
    // clearSalaryForm();
});

salaryTableRows.forEach(row => {
    row.addEventListener('click', () => {
        let [year, month] =  row.querySelector('td').innerHTML.split('-');
        console.log(`Clicked row for Month: ${month}, Year: ${year}`);
        get_salary(month, year).then(data => { 
            setDatatoSalaryForm(salaryData=data);
            openModal();
        });
    });
});

submitBtn && submitBtn.addEventListener('click', () => { submitForm('submit') });
deleteSalaryBtn && deleteSalaryBtn.addEventListener('click', () => { submitForm('delete') });

document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !modal.classList.contains('pointer-events-none')) closeModal();
});

// delegate in case form nodes re-render
document.addEventListener('click', (e) => {
    if (e.target && e.target.id === 'openSalaryBtn') openModal();
    if (e.target && e.target.id === 'closeFormBtn') closeModal();
});