# import frappe
# from frappe.utils import nowdate


# def expire_membership():
#     frappe.log_error("Expire Membership Scheduler Started", "Scheduler Debug")
#     today = nowdate()
#     membership = frappe.get_all(
#            "Library Membership",
#                 filters=[
#         ["status", "=", "Active"],
#         ["to_date", "<", today]
#     ],
#             fields=["name"]
#     )
#     for  m in membership:
#         doc=frappe.get_doc("Library Membership",m.name)
#         doc.status= "Expired"
#         doc.paid=0
#         doc.save()

#         expiry_email(doc)

# def expiry_email(membership):
#     member = frappe.get_doc("Library Member", membership.library_member)

#     frappe.sendmail(
#         recipients=[member.email],
#         subject="Expired membership regarding",
#         message=f"""
#         Hello {member.member_name},<br><br>
#         Your library membership has expired on <b>{membership.to_date}</b>.<br>
#         Please renew your membership to continue using library services.<br><br>
#         Thank you.
#         """
#     )
   