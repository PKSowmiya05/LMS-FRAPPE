# Copyright (c) 2026, Sowmiya and contributors
# For license information, please see license.txt

# import frappe

	
import frappe
from frappe.model.document import Document

class Penalty(Document):

   def before_save(self):
    if self.payment_status == "Paid" and not self.paid_on:
        self.paid_on = frappe.utils.today()

    def before_insert(self):
        if self.library_member:
            self.member_email = frappe.db.get_value(
                "Library Member",
                self.library_member,
                "email_id"
            )        

