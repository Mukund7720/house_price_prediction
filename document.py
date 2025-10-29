# python
# pip install python-docx

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm
from docx.enum.style import WD_STYLE_TYPE

# Brand palette
BRAND_PRIMARY = RGBColor(0, 130, 120)    # Teal
BRAND_DARK = RGBColor(15, 40, 55)        # Navy
ACCENT_GRAY = RGBColor(230, 236, 240)    # Light gray for fills

doc = Document()

# Page setup
section = doc.sections[0]
section.top_margin = Cm(2.0)
section.bottom_margin = Cm(2.0)
section.left_margin = Cm(2.0)
section.right_margin = Cm(2.0)

# Create paragraph style helpers
styles = doc.styles

# Title style
if 'Brand Title' not in styles:
    s = styles.add_style('Brand Title', WD_STYLE_TYPE.PARAGRAPH)
    s.font.name = 'Calibri'
    s.font.size = Pt(20)
    s.font.bold = True
    s.font.color.rgb = BRAND_DARK

# Heading style
if 'Brand Heading' not in styles:
    s = styles.add_style('Brand Heading', WD_STYLE_TYPE.PARAGRAPH)
    s.font.name = 'Calibri'
    s.font.size = Pt(14)
    s.font.bold = True
    s.font.color.rgb = BRAND_DARK

# Subheading style
if 'Brand Sub' not in styles:
    s = styles.add_style('Brand Sub', WD_STYLE_TYPE.PARAGRAPH)
    s.font.name = 'Calibri'
    s.font.size = Pt(12)
    s.font.bold = True
    s.font.color.rgb = BRAND_PRIMARY

# Body style
if 'Brand Body' not in styles:
    s = styles.add_style('Brand Body', WD_STYLE_TYPE.PARAGRAPH)
    s.font.name = 'Calibri'
    s.font.size = Pt(11)
    s.font.color.rgb = BRAND_DARK

# List style (numbered)
if 'Brand List' not in styles:
    s = styles.add_style('Brand List', WD_STYLE_TYPE.PARAGRAPH)
    s.font.name = 'Calibri'
    s.font.size = Pt(11)
    s.font.color.rgb = BRAND_DARK

def add_hr():
    p = doc.add_paragraph(style='Brand Body')
    p_run = p.add_run('―' * 64)
    p_run.font.size = Pt(8)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

def add_spacer(h=0.15):
    doc.add_paragraph().paragraph_format.space_after = Pt(h)

def add_colored_rule(color=BRAND_PRIMARY, thickness=3):
    p = doc.add_paragraph()
    r = p.add_run()
    r.text = ""
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_format = p.paragraph_format
    p_format.space_before = Pt(6)
    p_format.space_after = Pt(6)
    # Add bottom border via XML
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), str(thickness))   # size in eighths of a point
    bottom.set(qn('w:space'), '1')
    # Convert RGB to hex
    hex_color = f'{color.rgb:06X}' if hasattr(color, 'rgb') else '008278'
    bottom.set(qn('w:color'), hex_color)
    pbdr.append(bottom)
    pPr.append(pbdr)

def add_title_with_logo(title_text, logo_path='logo.png'):
    # Header table: logo + title for neat alignment
    table = doc.add_table(rows=1, cols=2)
    table.autofit = True
    table.allow_autofit = True
    table.columns[0].width = Inches(1.5)
    table.columns[1].width = Inches(5.5)

    # Cell styles
    for row in table.rows:
        for cell in row.cells:
            tc_pr = cell._tc.get_or_add_tcPr()
            shd = OxmlElement('w:shd')
            shd.set(qn('w:fill'), 'E6ECF0')  # light gray fill
            tc_pr.append(shd)

    # Logo cell
    logo_cell = table.cell(0, 0)
    p_logo = logo_cell.paragraphs[0]
    p_logo.alignment = WD_ALIGN_PARAGRAPH.LEFT
    try:
        run_logo = p_logo.add_run()
        run_logo.add_picture(logo_path, width=Inches(1.0))
    except Exception:
        p_logo.add_run('[Logo]')

    # Title cell
    title_cell = table.cell(0, 1)
    p_title = title_cell.paragraphs[0]
    p_title.style = 'Brand Title'
    run = p_title.add_run(title_text)
    # Accent underline separator below title
    add_colored_rule(BRAND_PRIMARY, 6)
    add_spacer(4)

def add_heading(text):
    p = doc.add_paragraph(style='Brand Heading')
    p.add_run(text)

def add_body(text):
    p = doc.add_paragraph(style='Brand Body')
    p.add_run(text)

def add_numbered(items):
    for idx, it in enumerate(items, start=1):
        p = doc.add_paragraph(style='Brand List')
        p.add_run(f"{idx}. {it}")

def add_table(headers, rows, header_fill='008278', header_font_rgb=RGBColor(255,255,255)):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        # Header shading and font color
        tc_pr = hdr_cells[i]._tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:fill'), header_fill)  # teal
        tc_pr.append(shd)
        for p in hdr_cells[i].paragraphs:
            for r in p.runs:
                r.font.color.rgb = header_font_rgb
                r.font.bold = True
    # Rows
    for row in rows:
        row_cells = table.add_row().cells
        for i, v in enumerate(row):
            row_cells[i].text = str(v)
            for p in row_cells[i].paragraphs:
                for r in p.runs:
                    r.font.color.rgb = BRAND_DARK
                    r.font.size = Pt(11)
    add_spacer()
    return table

# --------------------
# Build the document
# --------------------

add_title_with_logo('House Price Prediction using Machine Learning (INR)', 'logo.png')

# 1. Introduction
add_heading('1. Introduction')
add_body('A Streamlit-based ML app predicts house prices using features like median income, house age, rooms, population, and geo-coordinates. Outputs are shown in Indian Rupees (₹) with visual insights.')
add_hr()

# 2. Objectives
add_heading('2. Objectives')
add_numbered([
    'Build an accurate price prediction model.',
    'Analyze impact of features (income, age, location).',
    'Provide real-time predictions via Streamlit.',
    'Display outputs in ₹ with visuals.'
])
add_hr()

# 3. Problem Statement
add_heading('3. Problem Statement')
add_numbered([
    'Manual pricing is subjective and error-prone.',
    'Need a data-driven system to predict prices and support decision-making.'
])
add_hr()

# 4. Literature Review
add_heading('4. Literature Review')
add_numbered([
    'Uses insights from Boston and California Housing datasets.',
    'Applies regression methods; adapts outputs to Indian context (₹) and interpretable features.'
])
add_hr()

# 5. System Requirements
add_heading('5. System Requirements')
add_numbered([
    'Hardware: Intel i5+, 8 GB RAM, 500 MB storage.',
    'Software: Windows/Linux/macOS, Python 3.8+.',
    'Libraries: pandas, numpy, scikit-learn, matplotlib, plotly, streamlit, joblib.'
])
add_hr()

# 6. Methodology
add_heading('6. Methodology')
add_numbered([
    'Data: California Housing (20,640 records).',
    'Preprocessing: missing values, scaling, USD→INR, 80:20 split.',
    'Models: Linear Regression, Random Forest, XGBoost; best: Random Forest.',
    'Evaluation: see Metrics table.',
    'Deployment: Streamlit UI for inputs and price prediction in ₹ with feature-impact chart.'
])
# Metrics table
add_body('Metrics:')
add_table(
    headers=['Metric', 'Value'],
    rows=[
        ['MAE', '₹2,15,000'],
        ['RMSE', '₹3,45,000'],
        ['R² Score', '0.83']
    ]
)
add_hr()

# 7. Architecture
add_heading('7. Architecture')
add_numbered([
    'User Input',
    'Preprocessing',
    'Trained Random Forest',
    'Prediction (₹)',
    'Visualization (bar chart)'
])
add_hr()

# 8. Feature Guide
add_heading('8. Feature Guide')
add_table(
    headers=['Feature', 'Description', 'Effect on Price'],
    rows=[
        ['Median Income', 'Average income of area residents (₹10,000 units)', 'Higher income → higher price'],
        ['House Age', 'Age of the house (years)', 'Older houses → lower price'],
        ['Avg Rooms', 'Average number of rooms', 'More rooms → higher price'],
        ['Avg Bedrooms', 'Average number of bedrooms', 'More bedrooms → higher price'],
        ['Population', 'Total population in locality', 'Higher crowd → lower price'],
        ['Avg Occupancy', 'Average people per house', 'High occupancy → lower price'],
        ['Latitude', 'North–South position', 'Region affects price'],
        ['Longitude', 'East–West position', 'Region affects price']
    ]
)
add_hr()

# 9. Results
add_heading('9. Results')
add_numbered([
    'Reliable predictions; income and rooms most influential.',
    'Examples (predicted):'
])
add_table(
    headers=['Input (Summary)', 'Predicted Price'],
    rows=[
        ['Income 6.5, Age 10, Rooms 5', '₹68,25,000'],
        ['Income 3.0, Age 40, Rooms 4', '₹28,90,000']
    ]
)
add_hr()

# 10. Conclusion
add_heading('10. Conclusion')
add_numbered([
    'Accurate ML-based pricing with an interactive Streamlit app.',
    'Extend with Indian datasets, richer location features, and cloud deployment.'
])
add_hr()

# 11. Future Scope
add_heading('11. Future Scope')
add_numbered([
    'Live market APIs.',
    'Deep learning models.',
    'Mobile-friendly UI.',
    'Map-based price visualization.'
])
add_hr()

# 12. References
add_heading('12. References')
add_numbered([
    'Scikit-learn: California Housing Dataset',
    'Streamlit Documentation',
    'Kaggle: California Housing Notebooks',
    'A. Géron, Hands-On ML with Scikit-Learn & TensorFlow, O’Reilly'
])

# Footer note
add_spacer()
p = doc.add_paragraph(style='Brand Body')
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Generated by AI Fiesta')
r.font.color.rgb = BRAND_PRIMARY
r.font.italic = True

doc.save('House_Price_Prediction_INR.docx')
print('Saved: House_Price_Prediction_INR.docx')
