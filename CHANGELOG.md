# Invoice PDF Fixes

## Issue Found

The PDF did not match the expected invoice because the original HTML contained extra Shopify Order ID and Customer ID text in the header. This pushed the invoice title and order details out of alignment.

## Changes Made

1. Removed extra Shopify Order ID and Customer ID from the visible header.
2. Rebuilt the invoice header so "Invoice" appears on the left and order details appear on the right.
3. Added missing sender address details.
4. Updated footer email to match the expected PDF.
5. Adjusted spacing, table layout, and page margins for PDF rendering.
6. Replaced browser-flex layout with table-style layout because it is more reliable for PDF generation.

## Files

- Original HTML: `templates/invoice_original.html`
- Fixed HTML: `templates/invoice_fixed.html`
- Original PDF: `output/local_invoice_original.pdf`
- Fixed PDF: `output/local_invoice_fixed.pdf`
