# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pypdf",
# ]
# ///

import io
import zipfile
from pypdf import PdfReader

def verify_zip_archive():
    zip_path = "nasdaq100_executive_summaries_2025.zip"
    print("==================================================")
    print(f"VERIFYING ZIP ARCHIVE: {zip_path}")
    print("==================================================")
    
    try:
        with zipfile.ZipFile(zip_path, 'r') as archive:
            namelist = archive.namelist()
            print(f"Total files in ZIP: {len(namelist)}")
            
            # 1. Check file count (Nasdaq 100 has 101 listings due to multi-class shares)
            if len(namelist) != 101:
                print(f"WARNING: Expected exactly 101 listings, found {len(namelist)}.")
            else:
                print("  [+] Listing count is exactly 101.")
                
            # 2. Check each PDF structure & page budget
            mismatched_page_budget = []
            corrupted_pdfs = []
            
            for filename in namelist:
                if not filename.endswith(".pdf"):
                    print(f"  [-] Non-PDF file found: {filename}")
                    continue
                    
                # Read file content from zip
                try:
                    pdf_bytes = archive.read(filename)
                    pdf_file = io.BytesIO(pdf_bytes)
                    reader = PdfReader(pdf_file)
                    num_pages = len(reader.pages)
                    
                    if not (3 <= num_pages <= 6):
                        mismatched_page_budget.append((filename, num_pages))
                except Exception as e:
                    corrupted_pdfs.append((filename, str(e)))
                    
            # 3. Print Results
            print("\nVerification Results:")
            if corrupted_pdfs:
                print(f"  [-] Corrupted PDFs detected ({len(corrupted_pdfs)}):")
                for fn, err in corrupted_pdfs:
                    print(f"    * {fn}: {err}")
            else:
                print("  [+] No corrupted or unreadable PDFs detected.")
                
            if mismatched_page_budget:
                print(f"  [-] PDFs outside the 3-6 page range ({len(mismatched_page_budget)}):")
                for fn, pg_cnt in mismatched_page_budget:
                    print(f"    * {fn} has {pg_cnt} pages (Expected 3-6)")
            else:
                print("  [+] All generated PDFs are within the 3-6 page range.")
                
            if len(namelist) == 101 and not corrupted_pdfs and not mismatched_page_budget:
                print("\n==================================================")
                print("SUCCESS: 100% Validation Passed! The ZIP archive is ready.")
                print("==================================================")
                return True
            else:
                print("\n==================================================")
                print("FAILURE: Validation checks failed.")
                print("==================================================")
                return False
                
    except Exception as e:
        print(f"CRITICAL: Failed to open zip file: {e}")
        return False

if __name__ == "__main__":
    verify_zip_archive()
