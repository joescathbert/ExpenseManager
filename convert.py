import pandas as pd
import json

salaryList = []

df = pd.read_excel(r"C:\Projects\ExpenditureAnalysis\fun.xlsx")

for i in df.index:
    salaryList.append({
        "year": str(df["Year"][i]),
        "month": str(df["Month"][i]).zfill(2),
        "net_amount": float(df["Net Pay"][i]),
        "earnings": {
            "basic_salary": float(df["Basic Salary"][i]),
            "hra": float(df["HRA"][i]),
            "lta": float(df["LTA"][i]),
            "le": float(df["LE"][i]),
            "pa": float(df["PA"][i]),
            "ca": float(df["CA"][i]),
            "performance_pay": float(df["Performance Pay"][i]),
            "misc": float(df["Misc"][i]),
            "arrears_bs": float(df["Arrears - BS"][i]),
            "arrears_hr": float(df["Arrears - HR"][i]),
            "arrears_lt": float(df["Arrears - LT"][i]),
            "arrears_pr": float(df["Arrears - PR"][i]),
            "arrears_pp": float(df["Arrears - PP"][i]),
            "total_earnings": float(df["Total Earnings"][i]),
        },
        "deductions": {
            "pf": float(df["PF"][i]),
            "arrears_pf": float(df["Arrears PF"][i]),
            "prof_tax": float(df["Prof. Tax"][i]),
            "labor_welfare": float(df["Labor Welfare"][i]),
            "income_tax": float(df["Income Tax"][i]),
            "health_insurance": float(df["Health Insurance"][i]),
            "advance_salary_adjustment": float(df["Advance Salary Adjustment"][i]),
            "tcs_welfare_trust": float(df["TCS Welfare Trust"][i]),
            "total_deductions": float(df["Total Deductions"][i]),
        },
    })

with open('new.json', 'w') as json_file:
    json.dump(salaryList, json_file, indent=4)