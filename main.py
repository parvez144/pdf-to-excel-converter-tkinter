import os
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
from spk_theme import SPKTheme

# Core extraction libraries
import pandas as pd
import pdfplumber

class PDFToExcelConverter:
    def __init__(self, root):
        self.root = root
        
        # Try to set icon
        try:
            icon_path = self.get_icon_path()
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except Exception as e:
            print(f"Warning: Could not set icon: {str(e)}")
        
        SPKTheme.setup_window(self.root, "SheetSnap")
        self.setup_ui()

    def get_icon_path(self):
        """Get path to icon file, works for both development and packaged app"""
        try:
            base_dir = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
            icon_path = os.path.join(base_dir, "spk.ico")
            if not os.path.exists(icon_path):
                # Try alternative paths if needed
                icon_path = os.path.join(os.path.dirname(sys.executable), "spk.ico")
            return icon_path
        except Exception as e:
            print(f"Warning: Could not find icon: {str(e)}")
            return None

    def setup_ui(self):
        self.root.title("SheetSnap")
        self.root.geometry("700x500")
        self.root.resizable(False, False)

        # Header
        header = tk.Label(self.root, text="Select PDF File(s):")
        SPKTheme.style_label(header, header=True)
        header.pack(pady=5)

        # Input field
        self.input_entry = tk.Entry(self.root, width=70)
        SPKTheme.style_entry(self.input_entry)
        self.input_entry.pack(padx=10, pady=5)

        # Browse button
        browse_btn = tk.Button(self.root, text="Browse", command=self.browse_file)
        SPKTheme.style_button(browse_btn)
        browse_btn.pack(pady=5)

        # Output path display
        out_label = tk.Label(self.root, text="Output will be saved to:")
        SPKTheme.style_label(out_label)
        out_label.pack(pady=5)

        self.output_label = tk.Label(self.root, text="", anchor="w")
        SPKTheme.style_label(self.output_label, output=True)
        self.output_label.pack(padx=10, pady=5, fill="x")

        # Info label
        info = tk.Label(
            self.root,
            text="ℹ️ This tool extracts tables from PDF and saves them as Excel (.xlsx).\n"
                 "Works best with tabular PDFs. Each table will be a separate sheet.",
        )
        SPKTheme.style_label(info, info=True)
        info.pack(pady=10)

        # Sheet option label
        sheet_option_label = tk.Label(self.root, text="How to save tables in Excel:")
        SPKTheme.style_label(sheet_option_label)
        sheet_option_label.pack(pady=(10, 0))

        # Sheet option dropdown
        self.sheet_option = tk.StringVar(value="Each table in separate sheet")
        sheet_option_dropdown = ttk.Combobox(
            self.root,
            textvariable=self.sheet_option,
            values=["Each table in separate sheet", "All tables in one sheet"],
            state="readonly",
            width=35
        )
        SPKTheme.style_combobox(sheet_option_dropdown)
        sheet_option_dropdown.pack(pady=5)

        # Convert button
        self.convert_btn = tk.Button(
            self.root, text="Convert to Excel", command=self.start_conversion, padx=20, pady=5
        )
        SPKTheme.style_button(self.convert_btn)
        self.convert_btn.pack(pady=15)

        # Progress bar
        self.progress = ttk.Progressbar(self.root, mode='indeterminate', length=400)
        SPKTheme.style_progressbar(self.progress)

        # Status label
        self.status_label = tk.Label(self.root, text="")
        SPKTheme.style_label(self.status_label)
        self.status_label.pack(pady=5)

        # Footer
        footer = tk.Label(self.root, text="© 2025 | by spk")
        SPKTheme.style_footer(footer)
        footer.place(relx=1.0, rely=1.0, anchor='se', x=-10, y=-10)

    def browse_file(self):
        file_paths = filedialog.askopenfilenames(filetypes=[("PDF Files", "*.pdf")])
        if file_paths:
            self.selected_files = list(file_paths)
            self.input_entry.delete(0, tk.END)
            self.input_entry.insert(0, "; ".join(self.selected_files))
            self.update_output_path(self.selected_files[0])

    def update_output_path(self, input_path):
        if input_path and os.path.exists(input_path):
            pdf_file = Path(input_path)
            output_file = pdf_file.with_suffix('.xlsx')
            self.output_label.config(text=str(output_file))
        else:
            self.output_label.config(text="")

    def get_output_path(self, input_path):
        base, ext = os.path.splitext(input_path)
        output_path = f"{base}.xlsx"
        counter = 1
        while os.path.exists(output_path):
            output_path = f"{base}_{counter}.xlsx"
            counter += 1
        return output_path

    def start_conversion(self):
        if not hasattr(self, 'selected_files') or not self.selected_files:
            messagebox.showwarning("Warning", "Please select PDF files first.")
            return
        for file_path in self.selected_files:
            if not os.path.isfile(file_path) or not file_path.lower().endswith('.pdf'):
                messagebox.showwarning("Warning", f"Invalid file: {file_path}")
                return

        output_path = self.get_output_path(self.selected_files[0])
        if os.path.exists(output_path):
            result = messagebox.askyesno(
                "File Exists",
                f"Output file already exists:\n{output_path}\n\nDo you want to overwrite it?"
            )
            if not result:
                return

        self.progress.pack(pady=10)
        self.progress.start()
        self.convert_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Converting PDFs to Excel...")
        self.root.update()

        sheet_option = self.sheet_option.get()
        thread = threading.Thread(target=self.convert_pdf, args=(self.selected_files, output_path, sheet_option))
        thread.daemon = True
        thread.start()

    def convert_pdf(self, input_paths, output_path, sheet_option):
        print("Starting conversion...")
        try:
            table_count = self.pdf_to_excel(input_paths, output_path, sheet_option)
            print(f"Table count returned: {table_count}")
            self.root.after(0, self.conversion_finished, table_count, output_path)
        except Exception as e:
            print(f"Exception in convert_pdf: {e}")
            # Defensive: If file was created by accident, remove it
            if os.path.exists(output_path):
                try:
                    os.remove(output_path)
                    print("Removed Excel file after exception.")
                except Exception as ex:
                    print(f"Could not remove Excel file after exception: {ex}")
            self.root.after(0, self.conversion_error, str(e))

    def pdf_to_excel(self, pdf_paths, excel_path, sheet_option):
        """Extracts tables from multiple PDFs using pdfplumber with optional camelot fallback."""
        def make_unique_columns(columns):
            seen = {}
            result = []
            for col in columns:
                if col in seen:
                    seen[col] += 1
                    result.append(f"{col}_{seen[col]}")
                else:
                    seen[col] = 0
                    result.append(col)
            return result

        all_tables = []
        for pdf_path in pdf_paths:
            tables_found = []
            
            # 1. Try pdfplumber (Fastest and already a dependency)
            try:
                with pdfplumber.open(pdf_path) as pdf:
                    for page in pdf.pages:
                        page_tables = page.extract_tables()
                        for table in page_tables:
                            if table and len(table) > 1:
                                df = pd.DataFrame(table[1:], columns=make_unique_columns(table[0]))
                                tables_found.append(df)
                print(f"Extracted {len(tables_found)} tables from {os.path.basename(pdf_path)} using pdfplumber.")
            except Exception as e:
                print(f"pdfplumber failed for {pdf_path}: {e}")

            # 2. Optional Fallback: Camelot (Only if no tables found and camelot is installed)
            if not tables_found:
                try:
                    import camelot
                    print(f"Trying camelot for {pdf_path}...")
                    for flavor in ['lattice', 'stream']:
                        tables = camelot.read_pdf(pdf_path, pages='all', flavor=flavor)
                        if tables:
                            for table in tables:
                                df = table.df
                                # Use first row as header if it looks valid
                                if not df.empty:
                                    df.columns = make_unique_columns(df.iloc[0])
                                    df = df[1:].reset_index(drop=True)
                                    tables_found.append(df)
                            break # If lattice works, don't try stream
                    print(f"Extracted {len(tables_found)} tables using camelot fallback.")
                except ImportError:
                    print("Camelot not installed, skipping fallback.")
                except Exception as e:
                    print(f"Camelot fallback failed: {e}")

            all_tables.extend(tables_found)

        if not all_tables:
            return 0

        with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
            if sheet_option == "All tables in one sheet":
                combined = pd.concat(all_tables, ignore_index=True, sort=False)
                combined.to_excel(writer, sheet_name="AllTables", index=False)
            else:
                for idx, df in enumerate(all_tables):
                    sheet_name = f"Table{idx+1}"
                    # Excel sheet names are capped at 31 chars
                    df.to_excel(writer, sheet_name=sheet_name[:31], index=False)
        return len(all_tables)

    def conversion_finished(self, table_count, output_path):
        self.progress.stop()
        self.progress.pack_forget()
        self.convert_btn.config(state=tk.NORMAL)
        if table_count > 0:
            self.status_label.config(text=f"✅ {table_count} table(s) extracted and saved!")
            result = messagebox.askyesno(
                "Success",
                f"PDF converted successfully!\n\nOutput: {output_path}\n\n"
                "Would you like to open the output folder?"
            )
            if result:
                self.open_output_folder(output_path)
        else:
            self.status_label.config(text="❌ No tables found in the PDFs!")
            messagebox.showerror("No Tables Found", "No tables were detected in the PDFs. Try another file or check the PDFs' structures.")

    def conversion_error(self, error_message):
        self.progress.stop()
        self.progress.pack_forget()
        self.convert_btn.config(state=tk.NORMAL)
        self.status_label.config(text="❌ Conversion failed!")
        messagebox.showerror("Error", f"An error occurred during conversion:\n\n{error_message}")

    def open_output_folder(self, output_path):
        if output_path and os.path.exists(output_path):
            folder_path = os.path.dirname(output_path)
            try:
                if sys.platform == "win32":
                    os.startfile(folder_path)
                elif sys.platform == "darwin":
                    os.system(f"open '{folder_path}'")
                else:
                    os.system(f"xdg-open '{folder_path}'")
            except Exception as e:
                messagebox.showerror("Error", f"Could not open folder: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFToExcelConverter(root)
    root.mainloop()