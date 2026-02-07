import plistlib
import os

webarchive_path = '/Users/hynek.walner/Git/SciToolAgent/Biomni Lab.webarchive'
output_html_path = 'extracted_content.html'

def extract_html(path):
    with open(path, 'rb') as f:
        pl = plistlib.load(f)
    
    main_resource = pl.get('WebMainResource')
    if not main_resource:
        print("No WebMainResource found.")
        return

    data = main_resource.get('WebResourceData')
    if not data:
        print("No WebResourceData found.")
        return

    with open(output_html_path, 'wb') as f_out:
        f_out.write(data)
    
    print(f"Extracted {len(data)} bytes to {output_html_path}")

if __name__ == "__main__":
    extract_html(webarchive_path)
