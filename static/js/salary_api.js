async function get_salary(month, year) {
    salaryData = await fetch(`/api/get_salary?month=${month}&year=${year}`)
        .then(response => response.json())
        .then(data => { return data.data; });

    return salaryData;
}