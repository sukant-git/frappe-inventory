# Copyright (c) 2026, Sukant and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Item(Document):
	pass


@frappe.whitelist()
def get_all_items():
	return frappe.db.get_all("Item", fields=["name",  "item_name","item_code",])

