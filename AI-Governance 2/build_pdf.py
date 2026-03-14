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
        self.cell(0, 10, 'InsightMart Responsible AI Report (Module 2)', 0, 1, 'C')
        self.ln(5)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(2)

    def chapter_body(self, text):
        self.set_font('Courier', '', 9)
        # Handle encoding issues gracefully
        text = text.encode('latin-1', 'replace').decode('latin-1')
        self.multi_cell(0, 5, text)
        self.ln(5)

def main():
    pdf = PDF()
    
    # Page 1: JSON
    pdf.add_page()
    pdf.chapter_title('Requirement 1: responsible_ai_checklist.json')
    try:
        with open('responsible_ai_checklist.json', 'r', encoding='utf-8') as f:
            pdf.chapter_body(f.read())
    except:
        pdf.chapter_body('File not found.')
        
    # Page 2: YAML
    pdf.add_page()
    pdf.chapter_title('Requirement 2: bias_mitigation_plan.yaml')
    try:
        with open('bias_mitigation_plan.yaml', 'r', encoding='utf-8') as f:
            pdf.chapter_body(f.read())
    except:
        pdf.chapter_body('File not found.')
            
    # Page 3: Reflection MD
    pdf.add_page()
    pdf.chapter_title('Requirement 3: Design Integration Reflection (reflection.md)')
    try:
        with open('reflection.md', 'r', encoding='utf-8') as f:
            pdf.chapter_body(f.read())
    except:
        pdf.chapter_body('File not found.')
        
    pdf.output('InsightMart_Responsible_AI_Report.pdf', 'F')
    print("PDF generated successfully: InsightMart_Responsible_AI_Report.pdf")

if __name__ == '__main__':
    main()
