from pptx import Presentation
from pptx.util import Inches, Pt
import json
import sys

def main():
    try:
        with open('presentation_content.json', 'r') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading JSON: {e}")
        sys.exit(1)

    prs = Presentation()
    
    # Title Slide
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Hiring at Scale, Ethically:"
    subtitle.text = "Responsible AI for Candidate Screening"

    # Add content slides
    bullet_slide_layout = prs.slide_layouts[1]
    
    for slide_title, points in data.items():
        slide = prs.slides.add_slide(bullet_slide_layout)
        title_shape = slide.shapes.title
        title_shape.text = slide_title
        
        body_shape = slide.placeholders[1]
        tf = body_shape.text_frame
        
        for i, point in enumerate(points):
            if i == 0:
                tf.text = point
            else:
                p = tf.add_paragraph()
                p.text = point

    prs.save('TalentFlow_PitchDeck.pptx')
    print("Presentation generated successfully: TalentFlow_PitchDeck.pptx")

if __name__ == '__main__':
    main()
