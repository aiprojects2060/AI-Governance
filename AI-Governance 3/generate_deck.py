from pptx import Presentation
from pptx.util import Inches, Pt
import json
import sys

def main():
    try:
        with open('presentation_data.json', 'r') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading JSON: {e}")
        sys.exit(1)

    prs = Presentation()

    # 1. Title Slide
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Responsible AI Pitch Deck"
    subtitle.text = "MoveLogix Route-Optimization Ethics Review"

    # Define function to add content slides
    def add_bullet_slide(section_key):
        section = data.get(section_key)
        if not section: return
        bullet_slide_layout = prs.slide_layouts[1]
        slide = prs.slides.add_slide(bullet_slide_layout)
        title = slide.shapes.title
        title.text = section['title']
        
        body_shape = slide.placeholders[1]
        tf = body_shape.text_frame
        
        for i, point in enumerate(section['points']):
            if i == 0:
                tf.text = point
            else:
                p = tf.add_paragraph()
                p.text = point

    # Add slides dynamically based on json data
    slide_keys = [
        "system_overview",
        "ethical_risks",
        "mitigations",
        "transparency_measures",
        "governance_highlights",
        "next_steps"
    ]
    
    for key in slide_keys:
        add_bullet_slide(key)

    prs.save('ResponsibleAI_PitchDeck.pptx')
    print("Presentation generated successfully: ResponsibleAI_PitchDeck.pptx")

if __name__ == '__main__':
    main()
