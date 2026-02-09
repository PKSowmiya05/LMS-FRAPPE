// Copyright (c) 2026, Sowmiya and contributors
// For license information, please see license.txt

// frappe.ui.form.on("demo", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on("d", {
    refresh(frm){
        frm.add_custom_button("CALCULATE AGE", ()=>{
         frappe.call({ method: "library_management.library_management.doctype.demo.demo.calculate_age",
             args: { dob: frm.doc.age }, 
             callback: function (r) {
                 frappe.msgprint("Age: " + r.message); 
                }
    })     
    })
 }
});

