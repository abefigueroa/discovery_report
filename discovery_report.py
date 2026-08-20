from pathlib import Path
import xml.etree.ElementTree as ET
from tkinter import filedialog


def main():
    selected_xml_file = filedialog.askopenfilename()
    if selected_xml_file:

        xml_file_path = Path(selected_xml_file)
        tree = ET.parse(xml_file_path)
        root = tree.getroot()
        print("Root element:", root.tag)

        categories = set()

        for device_details in root:
            print("Device details:", device_details.tag)
            for detail in device_details:
                print("Detail element:", detail.tag)
                categories.add(detail.tag)

        print("Categories:", categories)

        sorted_categories = sorted(categories)

        print("Sorted categories:", sorted_categories)

if __name__ == "__main__":
    main()