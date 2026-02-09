# Copyright (c) 2026, Sowmiya and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document


@frappe.whitelist()
def calculate_age(dob):
	return 2026- int (dob)
		
