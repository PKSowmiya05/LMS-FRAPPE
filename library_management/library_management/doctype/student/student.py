# Copyright (c) 2026, Sowmiya and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document

class Student(Document):
    pass


def calculate_age(doc,method):
    frappe.log_error("123456", "DEBUG CALCULATE AGE")
    doc.age =2026 - int(doc.year_of_born)