import pandas as pd
from fpdf import FPDF

# Step 1: Read the data
df = pd.read_csv('data.csv')

# Step 2: Basic analysis
department_salary = df.groupby('Department')['Salary'].mean()
overall_avg_salary = df['Salary'].mean()

# Step 3: Create a PDF report
class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'Employee Salary Report', ln=True, align='C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 10)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

    def add_salary_section(self, df, department_salary, avg_salary):
        self.set_font('Arial', '', 12)
        self.cell(0, 10, 'Average Salary by Department:', ln=True)

        for dept, sal in department_salary.items():
            self.cell(0, 10, f'{dept}: ${sal:.2f}', ln=True)

        self.ln(5)
        self.cell(0, 10, f'Overall Average Salary: ${avg_salary:.2f}', ln=True)
        self.ln(10)

        self.cell(0, 10, 'Detailed Employee Data:', ln=True)
        self.ln(5)

        # Table headers
        self.set_fill_color(200, 220, 255)
        self.cell(50, 10, 'Name', 1, 0, 'C', 1)
        self.cell(50, 10, 'Department', 1, 0, 'C', 1)
        self.cell(50, 10, 'Salary', 1, 1, 'C', 1)

        # Table rows
        for index, row in df.iterrows():
            self.cell(50, 10, row['Name'], 1)
            self.cell(50, 10, row['Department'], 1)
            self.cell(50, 10, f"${row['Salary']}", 1, 1)

# Step 4: Generate PDF
pdf = PDF()
pdf.add_page()
pdf.add_salary_section(df, department_salary, overall_avg_salary)

# Step 5: Save PDF
pdf.output("Employee_Report.pdf")

print("PDF report generated successfully as 'Employee_Report.pdf'")
