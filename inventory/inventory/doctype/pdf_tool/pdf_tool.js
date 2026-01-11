frappe.ui.form.on('PDF TOOL', {
    refresh: function(frm) {
        if (frm.doc.docstatus === 1) {
            frm.add_custom_button(__('Download ZIP'), function() {
                frappe.call({

                    method: "inventory.inventory.doctype.pdf_tool.pdf_tool.get_images_in_pdf",
                    args: {
                        docname: frm.doc.name
                    },
                    callback: function(r) {
                        if (r.message) {

                            window.open(r.message, '_blank');
                        }
                    }
                });
            }, __("Actions"));
        }
    }
});


