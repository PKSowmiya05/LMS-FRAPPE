# Copyright (c) 2026, Sowmiya and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus
from frappe.utils  import add_days
from frappe.utils import getdate, nowdate

import frappe


class LibraryMembership(Document):

    def before_submit(self):
        if not self.paid:
            frappe.throw("Payment process should be completed")

        exists = frappe.get_all(
            "Library Membership",
           filters=[
        ["library_member", "=", self.library_member],
        ["docstatus", "=", 1],
        ["to_date", ">", self.from_date]
    ],
        )
        if exists:
            frappe.throw("There is an active membership for this member")

        self.status = "Active"
        loan_period = frappe.db.get_single_value("Library Setting", "loan_period") or 30
        self.to_date = add_days(self.from_date, loan_period)

@frappe.whitelist()
def check_membership(name):
    doc= frappe.get_doc('Library Membership',name)
    today = getdate(nowdate())
    if doc.docstatus == 1 and doc.to_date and doc.to_date < today:
        if doc.status!='Expired':
            frappe.db.set_value(
                'Library Membership',name,
                {
                    'status':'Expired',
                    'paid': 0
                }
            )
        
        
@frappe.whitelist()
def renew_membership(name):
        doc = frappe.get_doc("Library Membership",name)
        
        if doc.status != "Expired":
            frappe.throw("Only expired memberships can be renewed.")

        if not doc.paid:
            frappe.throw("Please complete payment to renew membership.")

        doc.status = "Active"
        doc.from_date = nowdate()
        loan_period = frappe.db.get_single_value("Library Setting", "loan_period") or 30
        doc.to_date = add_days(doc.from_date, loan_period)
        doc.save(ignore_permissions=True)
        renew_mail(doc)
        frappe.msgprint("Membership successfully renewed!")


def renew_mail(doc):
        member = frappe.get_doc("Library Member", doc.library_member)

        frappe.sendmail(
            recipients=[member.email],
            subject="Renewal of Library Membership -reg",
            message=f"""
            Greetings!!!
            Hello {member.member_name},<br><br>
            Your library membership has been <b>successfully renewed</b>.<br>
            Your membership is <br>
            Valid from: <b>{doc.from_date}</b><br>
            Valid till: <b>{doc.to_date}</b><br><br>
            Thank you.
            """
        )