from fpdf import FPDF, Align

pdf = FPDF()
# create PDF
pdf.add_page()

# header
pdf.set_font("helvetica", style="B", size=45)
heading = "CS50 Shirtificate"
center_x = ((pdf.epw - pdf.get_string_width(heading)) / 2) + 10
pdf.text(x=center_x, y=40, text=heading)

# paste image
pdf.image("shirtificate.png", w=pdf.epw, y=pdf.eph / 4, x=Align.C)

# name text
pdf.set_font("helvetica", style="B", size=20)
pdf.set_text_color("#ffffff")
name = input("Name: ").strip().title()
name_f = f"{name} took CS50"
length = pdf.get_string_width(name_f)
center_x = ((pdf.epw - length) / 2) + 10
center_y = pdf.eph / 2
pdf.text(x=center_x, y=center_y, text=name_f)

# save PDF
pdf.output("shirtificate.pdf")
