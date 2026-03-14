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
        self.cell(0, 10, 'TalentFlow Responsible AI Report (Capstone)', 0, 1, 'C')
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

    def add_file_content(self, title, filename):
        self.add_page()
        self.chapter_title(title)
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.chapter_body(f.read())
        except Exception as e:
            self.chapter_body(f'File not found: {e}')

def main():
    pdf = PDF()
    
    pdf.add_file_content('Requirement 1: Responsible AI Canvas (responsible_ai_canvas.md)', 'responsible_ai_canvas.md')
    pdf.add_file_content('Requirement 2: Bias Mitigation Plan (bias_mitigation_plan.md)', 'bias_mitigation_plan.md')
    pdf.add_file_content('Requirement 3: Presentation Source (presentation_content.json)', 'presentation_content.json')
    pdf.add_file_content('Requirement 3: Deck Generator (generate_deck.py)', 'generate_deck.py')
    pdf.add_file_content('Requirement 4: Reflection (reflection.md)', 'reflection.md')

    pdf.output('TalentFlow_Responsible_AI_Report.pdf', 'F')
    print("PDF generated successfully: TalentFlow_Responsible_AI_Report.pdf")

if __name__ == '__main__':
    main()
