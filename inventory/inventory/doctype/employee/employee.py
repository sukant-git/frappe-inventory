import frappe
from frappe.model.document import Document

class Employee(Document):

    def before_insert(self):
        self.set_company_images()

    def set_company_images(self):
        company_bg = frappe.get_single("Company BG")

        if not company_bg:
            return

        # Use YOUR field names
        self.company_name = company_bg.company_bg
        self.company_background = company_bg.background_image
