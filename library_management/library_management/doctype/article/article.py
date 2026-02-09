# Copyright (c) 2026, Sowmiya and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Article(Document):

    def before_insert(self):
            self.available_copies = self.total_copies

    def before_save(self):
        if self.available_copies <= 0:
            self.status = "Out of stock"
        else:
            self.status = "Available"
