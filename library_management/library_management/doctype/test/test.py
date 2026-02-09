# Copyright (c) 2026, test and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class test(Document):
 def on_update_after_submit(self):
    frappe.msgprint("submittable doctype editted")