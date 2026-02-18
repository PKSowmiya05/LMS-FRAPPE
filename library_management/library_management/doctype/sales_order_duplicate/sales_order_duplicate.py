# Copyright (c) 2026, Sowmiya and contributors
# For license information, please see license.txt


import frappe
from frappe.model.document import Document


class SalesOrderDuplicate(Document):

    def on_submit(self):

       
        if not frappe.db.exists("Customer", self.customer):
            c = frappe.new_doc("Customer")
            c.customer_name = self.customer
            c.customer_type = "Individual"
            c.insert(ignore_permissions=True)

        sales = frappe.new_doc("Sales Order")

        sales.customer = self.customer
        sales.company = self.company
        sales.currency = self.currency
        sales.exchange_rate = self.exchange_rate or 1
        sales.delivery_date = self.delivery_date
        sales.transaction_date = self.date or frappe.utils.nowdate()

      
        if self.items:

            for row in self.items:

                if not frappe.db.exists("Item", row.item_code):
                    item = frappe.new_doc("Item")
                    item.item_code = row.item_code
                    item.item_name = row.item_name 
                    item.insert()

                sales.append("items", {
                    "item_code": row.item_code,
                    "qty": row.qty ,
                    "rate": row.rate ,
                    "warehouse": frappe.db.get_single_value(
                        "Stock Settings",
                        "default_warehouse"
                    )
                })

      

        sales.insert()
        sales.submit()

        frappe.msgprint(f"Sales Order Created: {sales.name}")



def permission_query(user):

    roles = frappe.get_roles(user)

   
    if "Administrator" in roles:
        return "workflow_state in ('Draft','Submitted')"
        
    elif "Sales support" in roles:
        return "workflow_state in ('Reviewed','Verified')"

    elif "Sales Manager" in roles:
        return "workflow_state in ('Verified','Approved')"
    
    return "1=0"

  


@frappe.whitelist()
def create_data():

    doc = frappe.get_doc({
        "doctype": "Sales Order Duplicate",  
        "customer": "Sowmiya P K",
        "date": frappe.utils.today(),
        "rounding_adjustment": 14,
        "exchange_rate": 9,

        "currency": "INR",
        "company": "Aerele Technologies",

        "pricing_rule_detail": [
            {
                "pricing_rule": "PR-003",
                "item_code": "ITEM-003",
                "margin_type": "percentage",
                "rate_or_discount": 10
            }
        ],

        "payment_schedule": [
            {
                "due_date": "2026-02-26",
                "payment_amount": 20000,
                "paid_amount": 18000,
                "discount": 40,
                "discount_date":"2026-02-03"
            }
        ],

        "items": [
            {
                "item_code": "SKU004",
                "qty": 3,
                "rate": 523,
                "item_name": "Book"
            }
        ]
    })

    
    doc.insert()

    return {
        "message": "NEW SALES ORDER CREATED SUCCESSFULLY",
        "name": doc.name
    }

	
   
    
# def create_data(): 
#     doc = frappe.new_doc("Sales order Duplicate")
#     doc.customer = "Pooovi"
#     doc.date = frappe.utils.today()
#     doc.rounding_adjustment = "1"
#     doc.exchange_rate = "5"
#     doc.currency = "4"
#     doc.company = "AT"
          
#     doc.append("pricing_rule_detail",{
#         "pricing_rule":"PR-003",
#         "item_code":"ITEM-003",
#         "margin_type":"percentage",
#         "rate_or_discount":"30"
#     })
#     doc.append("payment_schedule",{
#         "due_date":"2026-02-18",
#         "payment_amount":"27400",
#         "paid_amount":"18560",
#         "discount":"10"
#     })

#     doc.insert()
   