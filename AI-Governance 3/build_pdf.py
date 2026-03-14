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
        self.cell(0, 10, 'MoveLogix Responsible AI Report (Module 3)', 0, 1, 'C')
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
    
    pdf.add_page()
    pdf.chapter_title('Requirement 1: presentation_data.json')
    try:
        with open('presentation_data.json', 'r', encoding='utf-8') as f:
            pdf.chapter_body(f.read())
    except Exception as e:
        pdf.chapter_body(f'File not found: {e}')
        
    pdf.add_page()
    pdf.chapter_title('Requirement 2: generate_deck.py Script')
    try:
        with open('generate_deck.py', 'r', encoding='utf-8') as f:
            pdf.chapter_body(f.read())
    except Exception as e:
        pdf.chapter_body('File not found.')

    pdf.add_page()
    pdf.chapter_title('Requirement 2: speaker_notes.txt')
    try:
        with open('speaker_notes.txt', 'r', encoding='utf-8') as f:
            pdf.chapter_body(f.read())
    except Exception as e:
        pdf.chapter_body('File not found.')
            
    pdf.add_page()
    pdf.chapter_title('Requirement 3: Communication Reflection (reflection.md)')
    try:
        with open('reflection.md', 'r', encoding='utf-8') as f:
            pdf.chapter_body(f.read())
    except Exception as e:
        pdf.chapter_body('File not found.')
        
    pdf.output('MoveLogix_Responsible_AI_Report.pdf', 'F')
    print("PDF generated successfully: MoveLogix_Responsible_AI_Report.pdf")

if __name__ == '__main__':
    main()
