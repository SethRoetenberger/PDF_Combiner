from pypdf import PdfWriter
import glob

merger = PdfWriter()

# Add entire files in order
files  = sorted(glob.glob(r"Z:\pdfTest\*.pdf", recursive=True))

for pdf in reversed(files):
    merger.append(pdf)
    

# Save the result

merger.write(r"Z:\pdfTest\combined_output.pdf")
merger.close()