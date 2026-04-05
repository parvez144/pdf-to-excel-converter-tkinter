import os
import sys
import tkinter as tk
from tkinter import ttk

class SPKTheme:
    # Colors
    BG_COLOR = "#2D2D2D"
    FG_COLOR = "white"
    ACCENT_COLOR = "#008080"
    BUTTON_BG = "#2c3e50"
    BUTTON_FG = "white"
    ENTRY_BG = "#F0F0F0"
    OUTPUT_BG = "#F0F0F0"
    OUTPUT_FG = "black"
    INFO_BG = "white"
    INFO_FG = "black"

    # Fonts
    FONT_HEADER = ("Helvetica", 12, "bold")
    FONT_LABEL = ("Helvetica", 11, "bold")
    FONT_ENTRY = ("Helvetica", 10)
    FONT_BUTTON = ("Inter", 12, "bold")
    FONT_FOOTER = ("Inter", 8, "italic")
    FONT_INFO = ("Helvetica", 9, "italic")
    FONT_OUTPUT = ("Helvetica", 9)

    # Window settings
    DEFAULT_GEOMETRY = "700x500"
    
    @staticmethod
    def get_icon_path():
        """Get path to icon file, works for both development and packaged app"""
        try:
            # Try multiple possible locations for the icon
            possible_paths = [
                os.path.join(os.path.dirname(os.path.abspath(__file__)), "spk.ico"),
                os.path.join(getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__))), "spk.ico"),
                os.path.join(os.path.dirname(sys.executable), "spk.ico"),
                "spk.ico"  # Current directory
            ]
            
            for path in possible_paths:
                if os.path.exists(path):
                    return path
            
            print("Warning: Icon file 'spk.ico' not found in known locations")
            return None
        except Exception as e:
            print(f"Warning: Error finding icon: {str(e)}")
            return None

    @staticmethod
    def setup_window(window, title, geometry=None):
        """Setup window with standard theme settings including icon"""
        # Configure basic window settings
        window.configure(bg=SPKTheme.BG_COLOR)
        window.title(title)
        window.geometry(geometry or SPKTheme.DEFAULT_GEOMETRY)
        window.resizable(False, False)
        
        # Try to set icon
        try:
            icon_path = SPKTheme.get_icon_path()
            if icon_path and os.path.exists(icon_path):
                window.iconbitmap(icon_path)
        except Exception as e:
            print(f"Warning: Could not set icon: {str(e)}")

    @staticmethod
    def style_button(widget):
        widget.configure(
            bg=SPKTheme.ACCENT_COLOR,
            fg=SPKTheme.BUTTON_FG,
            font=SPKTheme.FONT_BUTTON,
            activebackground=SPKTheme.BUTTON_BG,
            activeforeground=SPKTheme.BUTTON_FG,
            borderwidth=0,
            relief=tk.FLAT
        )

    @staticmethod
    def style_label(widget, header=False, info=False, output=False):
        if header:
            widget.configure(bg=SPKTheme.BG_COLOR, fg=SPKTheme.FG_COLOR, font=SPKTheme.FONT_HEADER)
        elif info:
            widget.configure(bg=SPKTheme.INFO_BG, fg=SPKTheme.INFO_FG, font=SPKTheme.FONT_INFO)
        elif output:
            widget.configure(bg=SPKTheme.OUTPUT_BG, fg=SPKTheme.OUTPUT_FG, font=SPKTheme.FONT_OUTPUT)
        else:
            widget.configure(bg=SPKTheme.BG_COLOR, fg=SPKTheme.FG_COLOR, font=SPKTheme.FONT_LABEL)

    @staticmethod
    def style_entry(widget):
        widget.configure(bg=SPKTheme.ENTRY_BG, font=SPKTheme.FONT_ENTRY, relief=tk.FLAT)

    @staticmethod
    def style_footer(widget):
        widget.configure(bg=SPKTheme.BG_COLOR, fg=SPKTheme.FG_COLOR, font=SPKTheme.FONT_FOOTER)

    @staticmethod
    def style_combobox(widget):
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TCombobox",
                        fieldbackground=SPKTheme.ENTRY_BG,
                        background=SPKTheme.ENTRY_BG,
                        foreground="black",
                        font=SPKTheme.FONT_LABEL)
        widget.configure(font=SPKTheme.FONT_LABEL)

    @staticmethod
    def style_progressbar(widget):
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TProgressbar", background=SPKTheme.ACCENT_COLOR)