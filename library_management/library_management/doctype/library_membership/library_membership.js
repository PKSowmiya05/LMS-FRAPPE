// Copyright (c) 2026, Sowmiya and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Library Membership", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on('Library Membership', {
    onload: function(frm){
      frappe.call(
        {
            method:"library_management.library_management.doctype.library_membership.library_membership.check_membership",
            args:{
                name:frm.doc.name
            },
            callback:function(){
                frm.reload_doc();
            }
        }
      )
    },


    refresh: function(frm) {
        
        if (frm.doc.status === "Expired") {
            frm.add_custom_button(__('Renew Membership'), function () {
                frappe.call({
                    method: "library_management.library_management.doctype.library_membership.library_membership.renew_membership",
                    args: {
                        name: frm.doc.name
                    },
                    callback: function () {
                        frm.reload_doc();
                        frappe.msgprint("Membership renewed successfully");
                    }
                });
            });
        }
    },

    
     
});



