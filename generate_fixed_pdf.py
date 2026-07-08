from weasyprint import HTML

HTML("templates/invoice_fixed.html").write_pdf(
    "output/local_invoice_fixed.pdf"
)

print("Fixed PDF generated.")