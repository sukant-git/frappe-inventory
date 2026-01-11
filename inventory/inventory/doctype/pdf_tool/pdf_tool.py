import frappe
import zipfile
import os
import fitz

from frappe.model.document import Document
from frappe.utils.file_manager import save_file, get_file_path

class PDFTOOL(Document):
	pass

# @frappe.whitelist()
# def generate_zip_for_pdf(docname):

#     file_info = frappe.db.get_value(
#         "File",
#         {
#             "attached_to_doctype": "PDF TOOL",
#             "attached_to_name": docname,
#             "file_name": ["like", "%.pdf"]
#         },
#         ["name", "file_name"],
#         as_dict=True
#     )
#     pdf_name = file_info.file_name
	
#     if not file_info:
#         frappe.throw("NO PDF IS UPLOADED IN THE FIELD")

#     pdf_path = get_file_path(file_info.file_name)

#     zip_name = f"{docname}.zip"
#     zip_path = os.path.join("/tmp", zip_name)


#     with zipfile.ZipFile(zip_path, "w") as zipf:
#         zipf.write(pdf_path, arcname=pdf_name)

#     with open(zip_path, "rb") as f:
#         new_file = save_file(
#             fname=zip_name,
#             content=f.read(),
#             dt="PDF TOOL",
#             dn=docname,
#             is_private=1
#         )

#     return new_file.file_url



import frappe
import zipfile
import os
import fitz  
from frappe.model.document import Document
from frappe.utils.file_manager import save_file, get_file_path

@frappe.whitelist()
def get_images_in_pdf(docname):
	file_info = frappe.db.get_value(
		"File",
		{
			"attached_to_doctype": "PDF TOOL",
			"attached_to_name": docname,
			"file_name": ["like", "%.pdf"]
		},
		["file_name"],
		as_dict=True
	)

	if not file_info:
		frappe.throw("No PDF is uploaded in the field")

	pdf_name = file_info.file_name
	pdf_path = get_file_path(pdf_name)

	temp_folder = os.path.join("/tmp", f"{docname}_images")
	os.makedirs(temp_folder, exist_ok=True)

	try:
		doc = fitz.open(pdf_path)
	except Exception as e:
		frappe.throw(f"Failed to open PDF: {str(e)}")

	image_count = 0

	for page_no, page in enumerate(doc):
		for img_index, img in enumerate(page.get_images(full=True)):
			xref = img[0]
			base_image = doc.extract_image(xref)
			image_bytes = base_image["image"]
			image_ext = base_image["ext"]
			image_name = f"image_page{page_no+1}_{img_index+1}.{image_ext}"
			image_path = os.path.join(temp_folder, image_name)
			with open(image_path, "wb") as img_file:
				img_file.write(image_bytes)
			image_count += 1

	doc.close()

	if image_count == 0:
		frappe.throw("No images found in PDF")

	zip_name = f"{docname}_images.zip"
	zip_path = os.path.join("/tmp", zip_name)

	with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
		for file_name in os.listdir(temp_folder):
			file_path = os.path.join(temp_folder, file_name)
			zipf.write(file_path, arcname=file_name)

	with open(zip_path, "rb") as f:
		new_file = save_file(
			fname=zip_name,
			content=f.read(),
			dt="PDF TOOL",
			dn=docname,
			is_private=1
		)
		return new_file.file_url
 
