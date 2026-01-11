import frappe

def set_company_images(doc, method):
    company_bg = frappe.get_single("Company BG")

    if not company_bg:
        return

    doc.company_name = company_bg.company_bg
    doc.company_background = company_bg.background_image

# @frappe.whitelist()
# def get_company_images():
#     company_doc = frappe.get_single("Company BG")
#     if not company_doc:
#         return {
#             "company_name": "",
#             "company_background": ""
#         }
#     return {
#         "company_name": company_doc.company_bg,
#         "company_background": company_doc.background_image
#     }
