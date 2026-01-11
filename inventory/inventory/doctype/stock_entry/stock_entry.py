import frappe
from frappe.model.document import Document
class StockEntry(Document):

    def validate(self):
        if not self.item_name:
            frappe.throw("Item is required")

        if not self.location:
            frappe.throw("Location is required")

        if (self.in_qty or 0) > 0 and (self.out_qty or 0) > 0:
            frappe.throw("Enter either In Qty or Out Qty, not both")

        self.item_code = frappe.db.get_value(
            "Item",
            self.item_name,
            "item_code"
        )
        if not self.item_code:
            frappe.throw("Invalid Item selected")

    def on_submit(self):
        self.update_stock(direction=1)
        
    def on_cancel(self):
        self.update_stock(direction=-1)

    def update_stock(self, direction):
        in_qty = self.in_qty or 0
        out_qty = self.out_qty or 0
        qty_change = (in_qty - out_qty) * direction
        sb_name = frappe.db.exists(
            "Stock Balance",
            {
                "item_name": self.item_name,
                "location": self.location
            }
        )
        if sb_name:
            sb = frappe.get_doc("Stock Balance", sb_name)
            current_qty = sb.quantity or 0
            new_qty = current_qty + qty_change
        else:
            new_qty = qty_change

        if new_qty < 0:
            frappe.throw("Stock cannot be negative")

        if sb_name:
            sb.quantity = new_qty
            sb.save(ignore_permissions=True)
        else:
            sb = frappe.get_doc({
                "doctype": "Stock Balance",
                "item_name": self.item_name,
                "item_code": self.item_code,
                "location": self.location,
                "quantity": new_qty
            })
            sb.insert(ignore_permissions=True)

# @frappe.whitelist()
# def get_all_SB():
#     return frappe.db.get_all(
#         "Stock Balance",
#         fields=["name", "item_name", "item_code", "location", "quantity","location"]
#     )



