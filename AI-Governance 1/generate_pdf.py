import sys
import subprocess

try:
    from fpdf import FPDF
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "fpdf"])
    from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'FinWise Credit Responsible AI Report', 0, 1, 'C')
        self.ln(5)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(2)

    def chapter_body(self, text):
        self.set_font('Courier', '', 10)
        # handle encoding issues
        text = text.encode('latin-1', 'replace').decode('latin-1')
        self.multi_cell(0, 5, text)
        self.ln(5)

def main():
    pdf = PDF()
    pdf.add_page()
    
    # 1. JSON Table
    pdf.chapter_title('Requirement 1: risk_table.json')
    try:
        with open('risk_table.json', 'r') as f:
            pdf.chapter_body(f.read())
    except:
        pdf.chapter_body('File not found.')
        
    pdf.add_page()
    
    # 2. Python Script
    pdf.chapter_title('Requirement 2: analyze_risks.py Script')
    try:
        with open('analyze_risks.py', 'r') as f:
            pdf.chapter_body(f.read())
    except:
        pdf.chapter_body('File not found.')
        
    # Python Output
    pdf.chapter_title('Python Script Output')
    try:
        with open('analyze_output.txt', 'r') as f:
            pdf.chapter_body(f.read())
    except:
        pdf.chapter_body('File not found.')
        
    pdf.add_page()
    
    # 3. Reflection
    pdf.chapter_title('Requirement 3: Ethics Reflection (reflection.md)')
    try:
        with open('reflection.md', 'r') as f:
            pdf.chapter_body(f.read())
    except:
        pdf.chapter_body('File not found.')
        
    pdf.output('FinWise_Credit_Responsible_AI_Report.pdf', 'F')
    print("PDF generated successfully: FinWise_Credit_Responsible_AI_Report.pdf")

if __name__ == '__main__':
    main()
