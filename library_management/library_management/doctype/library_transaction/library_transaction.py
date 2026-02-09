# Copyright (c) 2026, Sowmiya and contributors
# For license information, please see license.txt

# import frappe
import frappe
from frappe.model.document import Document
from frappe.model.docstatus import DocStatus
from frappe.utils import date_diff
from frappe.utils import nowdate


class LibraryTransaction(Document):

    def before_submit(self):
        # membership = frappe.get_doc("Library Membership", self.membership)

        # if membership.to_date < nowdate():
        #     frappe.throw("Membership has expired. Please renew to continue.")

        article = frappe.get_doc("Article", self.article)

        if self.type == "Issue":
            self.validate_issue()
            self.validate_maximum_limit()
            article.available_copies -= 1
            article.status = (
                "Issued" if article.available_copies == 0 else "Available"
            )
            article.save(ignore_permissions=True)

        elif self.type == "Return":
            self.validate_return()
            article.available_copies += 1
            article.status = "Available"
            article.save(ignore_permissions=True)

    def on_submit(self):
        if self.type == "Return":
            self.calculate_penalty()

    def validate_issue(self):
        self.validate_membership()
        article = frappe.get_doc("Article", self.article)

        if article.available_copies <= 0:
            frappe.throw("Article is out of stock")

    def validate_return(self):
        article = frappe.get_doc("Article", self.article)

        if article.available_copies >= article.total_copies:
            frappe.throw("Article cannot be returned without being issued")

    def validate_membership(self):
        valid_membership = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": DocStatus.submitted(),
                "from_date": ("<=", self.date),
                "to_date": (">=", self.date),
            },
        )

        if not valid_membership:
            frappe.throw("The member does not have a valid membership")

    def validate_maximum_limit(self):
        max_articles = frappe.db.get_single_value(
            "Library Setting",
            "maximum_number_of_issued_articles",
        ) or 0

        count = frappe.db.count(
            "Library Transaction",
            {
                "library_member": self.library_member,
                "type": "Issue",
                "docstatus": DocStatus.submitted(),
            },
        )

        if count >= max_articles:
            frappe.throw("Maximum limit reached for issuing articles")

    def calculate_penalty(self):

        if self.penalty_calculated:
            return

        if not self.return_date or not self.due_date:
            return

        if self.return_date <= self.due_date:
            self.penalty_calculated = 1
            return

        late_days = date_diff(self.return_date, self.due_date)

        fine_per_day = frappe.db.get_single_value(
            "Library Setting",
            "fine_per_day",
        ) or 0

        total_fine = late_days * fine_per_day

        if total_fine > 0:
            penalty = frappe.new_doc("Penalty")
            penalty.library_member = self.library_member
            penalty.library_transaction = self.name
            penalty.late_days = late_days
            penalty.total_fine = total_fine
            penalty.payment_status = "Unpaid"
            penalty.insert()

        self.db_set("penalty_calculated", 1)
