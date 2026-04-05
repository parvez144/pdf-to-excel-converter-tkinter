# 📄 SheetSnap - PDF to Excel Converter

**SheetSnap** is a modern, user-friendly Python desktop application designed to extract tables from PDF files and save them directly into Microsoft Excel (.xlsx) spreadsheets. 

Built with **Tkinter** and powered by **pdfplumber**, **pandas**, and **openpyxl**, SheetSnap provides a seamless experience for data extraction with a clean and intuitive interface.

---

## ✨ Features

- 🚀 **Fast Table Extraction**: Efficiently extracts tables from text-based PDFs.
- 📊 **Smart Excel Formatting**: 
    - Save each table in its own separate sheet.
    - Consolidate all tables into a single sheet.
- 🎨 **Modern GUI**: Styled with a custom theme and progress feedback.
- 🛠️ **Error Handling**: Built-in validation and user-friendly error messages.
- 📁 **Auto-Open Folder**: Automatically opens the destination folder once conversion is complete.
- 🛡️ **Duplicate Detection**: Safely handles file naming to prevent accidental overwrites.
- 🖼️ **Custom Icon**: Professional look with a dedicated app icon (`spk.ico`).

---

## 🛠️ Required Libraries

To run SheetSnap, you'll need the following Python libraries installed:

- **pandas**: For data manipulation and analysis.
- **pdfplumber**: For PDF table extraction.
- **openpyxl**: To read and write Excel files.

---

## 🚀 Getting Started

### 1. Installation

Clone or download this repository, then install the required dependencies:

```bash
pip install -r requirements.txt
```

### 2. Running the Application

Launch the app by running the main Python script:

```bash
python main.py
```

### 3. Usage Steps

1. **Select PDF(s)**: Click the **Browse** button and select one or more PDF files.
2. **Choose Save Option**: Select whether you want tables in separate sheets or combined into one.
3. **Convert**: Click **Convert to Excel**.
4. **Done!**: Once finished, the output folder will open, showing your new Excel files.

---

## 📝 Important Notes

- **Text-Based PDFs Only**: This tool works best with PDFs that contain selectable text and clear table structures. Scanned or image-based PDFs (OCR) are currently not supported.
- **Camelot Fallback**: If standard extraction fails, the tool can use [Camelot](https://camelot-py.readthedocs.io/en/master/) (if installed) as a fallback for complex table layouts.
    - *Note: Camelot requires `ghostscript` to be installed on your system PATH.*

---

## 🎨 Customization

- **Icon**: Replace `spk.ico` with your own `.ico` file to change the app's appearance.
- **Theme**: Modify `spk_theme.py` to customize colors, fonts, and button styles.

---

## 🛡️ License

This project is licensed under the **MIT License**. Feel free to use, modify, and distribute it.

---

## 🙌 Credits

Developed by **spk**.  
Special thanks to the developers of `pdfplumber`, `pandas`, and `openpyxl`.

---

**⭐ If you find this project useful, consider giving it a star!**