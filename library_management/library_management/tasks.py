import frappe
from frappe.utils.background_jobs import enqueue


def greet(name):
    print(f"Hello {name}, this is a background job running!")
    frappe.logger().info(f"Greeted {name} in background job")  

def enqueue_greet(name):
    enqueue('library_management.library_management.tasks.greet', queue='default', timeout=60, name=name)

# def scheduler_event():
#     print("Scheduler executed succefully ")
#     frappe.logger().info("Scheduler job automated ")