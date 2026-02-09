// Copyright (c) 2026, Sowmiya and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Student", {
// 	refresh(frm) {

// 	},
// });

// frappe.ui.form.on("Student", {
//    refresh(frm){
//        frm.add_custom_button("CALCULATE AGE", ()=>{
//         frappe.call({ 
//             method: "library_management.library_management.doctype.student.student.calculate_age",
//             args: { 
//                 dob : frm.doc.year_of_born 
//             }, 
//             callback: function (r) {
//                 frappe.msgprint("Age: " + r.message); 
//                }
//     })     
//    })
//  }
// });
