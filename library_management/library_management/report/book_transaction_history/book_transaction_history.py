
import frappe

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    return columns, data
def get_columns():
    return [{
        "label":"Library Member",
        "fieldname": "library_member",
        "fieldtype":"Data",
         "width": 180
    },
    {
         "label":"Article",
        "fieldname": "article",
        "fieldtype":"Data",
    
         "width": 180
    },
       {
            "label": "Issued On",
            "fieldname": "date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Due Date",
            "fieldname": "due_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Returned On",
            "fieldname": "return_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Status",
            "fieldname": "type",
            "fieldtype": "Data",
            "width": 120
        }
    ]

def get_data(filters):
    conditions = {}
    

    if filters.get("library_member"):
        conditions["library member"] = filters.get("library member")

    if filters.get("type"):
        conditions["type"]= filters.get("type")
   

    transaction = frappe.get_all(
        "Library Transaction",
        filters=conditions,
        fields=[
            "library_member",
            "article",
            "date",
            "due_date",
            "return_date",
            "type"
        ]
    )
    for t in transaction:
        t["library_member"]=frappe.get_value("Library Member",t["library_member"],"full_name")
        t["article"]=frappe.get_value("Article",t["article"],"article_name")

    return transaction
