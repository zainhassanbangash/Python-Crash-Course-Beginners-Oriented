# Interactive QR code generator using Tkinter.
import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox, ttk

import qrcode
from PIL import Image, ImageTk


UI_ACCENT_COLOR = "#123B3A"
PREVIEW_LIMIT = 520

THEMES = {
    "Light": {
        "background": "#F5F7F7",
        "panel": "#FFFFFF",
        "surface": "#E7EFED",
        "text": "#173331",
        "muted": "#667775",
        "accent": "#123B3A",
        "border": "#CDD9D6",
        "selected_text": "#FFFFFF",
    },
    "Dark": {
        "background": "#172120",
        "panel": "#202D2B",
        "surface": "#2B3B38",
        "text": "#EAF4F1",
        "muted": "#B4C4C0",
        "accent": "#75D0B3",
        "border": "#445752",
        "selected_text": "#172120",
    },
}


class QRCodeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Gen")
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = min(760, max(620, screen_width - 80))
        window_height = min(900, max(680, screen_height - 100))
        x = max(0, (screen_width - window_width) // 2)
        y = max(0, (screen_height - window_height) // 2)
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.root.minsize(min(620, window_width), min(680, window_height))
        self.root.protocol("WM_DELETE_WINDOW", self.root.destroy)

        self.style = ttk.Style(root)
        self.style.theme_use("clam")
        self.theme_name = "Light"

        self.fill_color = None
        self.back_color = None
        self.generated_image = None
        self.preview_photo = None

        self.content_type = tk.StringVar(value="Link")
        self.box_size = tk.StringVar(value="10")

        self._build_ui()
        self._apply_theme()

    def _build_ui(self):
        app_area = ttk.Frame(self.root, style="App.TFrame")
        app_area.pack(fill="both", expand=True)
        self.app_canvas = tk.Canvas(app_area, highlightthickness=0, bd=0)
        self.app_canvas.pack(side="left", fill="both", expand=True)
        self.app_scrollbar = ttk.Scrollbar(app_area, orient="vertical", command=self.app_canvas.yview)
        self.app_scrollbar.pack(side="right", fill="y")
        self.app_canvas.configure(yscrollcommand=self.app_scrollbar.set)

        main = ttk.Frame(self.app_canvas, padding=18, style="Main.TFrame")
        self.main_window = self.app_canvas.create_window((0, 0), window=main, anchor="nw")
        main.bind("<Configure>", self._update_scroll_region)
        self.app_canvas.bind("<Configure>", self._resize_main_frame)
        self.app_canvas.bind_all("<MouseWheel>", self._scroll_main_window)
        self.app_canvas.bind_all("<Button-4>", self._scroll_main_window)
        self.app_canvas.bind_all("<Button-5>", self._scroll_main_window)

        header = ttk.Frame(main, style="Main.TFrame")
        header.pack(fill="x")
        ttk.Label(header, text="QR Gen", style="Heading.TLabel").pack(side="left", anchor="w")
        self.theme_button = ttk.Button(header, command=self._toggle_theme, style="Theme.TButton")
        self.theme_button.pack(side="right", padx=(8, 0))
        ttk.Label(
            main,
            text="Choose what to encode, customize the QR code, and preview it before saving.",
            wraplength=390,
            style="Body.TLabel",
        ).pack(anchor="w", pady=(4, 14))

        ttk.Label(main, text="What would you like to add?", style="Section.TLabel").pack(anchor="w", pady=(0, 5))
        type_row = ttk.Frame(main, relief="groove", padding=4, style="Panel.TFrame")
        type_row.pack(fill="x", pady=(0, 10))
        ttk.Radiobutton(
            type_row, text="🔗  Website link", variable=self.content_type, value="Link", style="Choice.Toolbutton"
        ).pack(side="left", expand=True, fill="x", padx=(0, 3))
        ttk.Radiobutton(
            type_row, text="✍  Plain text", variable=self.content_type, value="Text", style="Choice.Toolbutton"
        ).pack(side="left", expand=True, fill="x", padx=(3, 0))

        ttk.Label(main, text="Your content:", style="Section.TLabel").pack(anchor="w")
        content_box = ttk.Frame(main, style="Main.TFrame")
        content_box.pack(fill="x", pady=(4, 12))
        self.content_input = tk.Text(
            content_box,
            height=2,
            wrap="word",
            undo=True,
            font=("TkDefaultFont", 17),
            padx=8,
            pady=6,
            relief="flat",
            highlightthickness=1,
        )
        self.content_input.pack(side="left", fill="x", expand=True)
        self.content_scrollbar = ttk.Scrollbar(content_box, orient="vertical", command=self.content_input.yview)
        self.content_scrollbar.pack(side="right", fill="y")
        self.content_input.configure(yscrollcommand=self.content_scrollbar.set)
        self.content_input.bind("<<Modified>>", self._on_content_changed)
        self.content_input.bind("<MouseWheel>", self._scroll_content)
        self.content_input.bind("<Button-4>", self._scroll_content)
        self.content_input.bind("<Button-5>", self._scroll_content)

        size_row = ttk.Frame(main, style="Main.TFrame")
        size_row.pack(fill="x", pady=(0, 12))
        ttk.Label(size_row, text="Box size (pixels per QR module):", style="Body.TLabel").pack(side="left")
        self.size_spinner = tk.Spinbox(
            size_row, from_=1, to=50, width=6, textvariable=self.box_size, command=self._invalidate_preview
        )
        self.size_spinner.pack(side="right")
        self.size_spinner.bind("<KeyRelease>", self._invalidate_preview)

        colors = ttk.LabelFrame(main, text="Colors", padding=10, style="Panel.TLabelframe")
        colors.pack(fill="x", pady=(0, 12))
        self.fill_button = ttk.Button(colors, text="Choose foreground color…", command=self._choose_fill_color)
        self.fill_button.pack(fill="x", pady=(0, 6))
        self.back_button = ttk.Button(colors, text="Choose background color…", command=self._choose_back_color)
        self.back_button.pack(fill="x")

        actions = ttk.Frame(main, style="Main.TFrame")
        actions.pack(fill="x", pady=(0, 10))
        ttk.Button(actions, text="Generate preview", command=self.generate).pack(side="left")
        self.save_button = ttk.Button(actions, text="Save PNG…", command=self.save, state="disabled")
        self.save_button.pack(side="right")

        self.status = ttk.Label(main, text="Enter content to get started.", wraplength=390, style="Body.TLabel")
        self.status.pack(anchor="w", pady=(0, 8))

        preview_frame = ttk.LabelFrame(main, text="Preview", padding=10, style="Panel.TLabelframe")
        preview_frame.pack(fill="both", expand=True)
        self.preview_label = ttk.Label(
            preview_frame, text="Your QR code will appear here.", anchor="center", style="Body.TLabel"
        )
        self.preview_label.pack(fill="both", expand=True)

    def _apply_theme(self):
        palette = THEMES[self.theme_name]
        bg, panel, surface = palette["background"], palette["panel"], palette["surface"]
        fg, muted, accent = palette["text"], palette["muted"], palette["accent"]
        selected_fg, border = palette["selected_text"], palette["border"]

        self.root.configure(bg=bg)
        self.app_canvas.configure(bg=bg)
        self.content_input.configure(
            bg=panel,
            fg=fg,
            insertbackground=fg,
            highlightbackground=border,
            highlightcolor=accent,
        )
        self.size_spinner.configure(
            bg=panel,
            fg=fg,
            insertbackground=fg,
            buttonbackground=surface,
            relief="flat",
            highlightthickness=1,
            highlightbackground=border,
        )

        self.style.configure(".", background=bg, foreground=fg, fieldbackground=panel)
        self.style.configure("TFrame", background=bg)
        self.style.configure("App.TFrame", background=bg)
        self.style.configure("Main.TFrame", background=bg)
        self.style.configure("Panel.TFrame", background=panel)
        self.style.configure("TLabel", background=bg, foreground=fg)
        self.style.configure("Heading.TLabel", background=bg, foreground=fg, font=("TkDefaultFont", 16, "bold"))
        self.style.configure("Section.TLabel", background=bg, foreground=fg, font=("TkDefaultFont", 10, "bold"))
        self.style.configure("Body.TLabel", background=bg, foreground=muted)
        self.style.configure("TButton", background=surface, foreground=fg, padding=(9, 6), borderwidth=0)
        self.style.map("TButton", background=[("active", accent)], foreground=[("active", selected_fg)])
        self.style.configure("Theme.TButton", background=accent, foreground=selected_fg, padding=(10, 5))
        self.style.map("Theme.TButton", background=[("active", surface)], foreground=[("active", fg)])
        self.style.configure(
            "Choice.Toolbutton", background=panel, foreground=fg, padding=(10, 9), borderwidth=0, anchor="center"
        )
        self.style.map(
            "Choice.Toolbutton",
            background=[("selected", accent), ("active", surface)],
            foreground=[("selected", selected_fg), ("active", fg)],
        )
        self.style.configure("Panel.TLabelframe", background=panel, foreground=fg, bordercolor=border)
        self.style.configure("Panel.TLabelframe.Label", background=panel, foreground=fg)
        self.style.configure("TScrollbar", background=surface, troughcolor=bg, bordercolor=bg, arrowcolor=fg)
        self.theme_button.configure(text="☾ Dark mode" if self.theme_name == "Light" else "☀ Light mode")

    def _toggle_theme(self):
        self.theme_name = "Dark" if self.theme_name == "Light" else "Light"
        self._apply_theme()

    def _resize_main_frame(self, event):
        self.app_canvas.itemconfigure(self.main_window, width=event.width)

    def _update_scroll_region(self, _event=None):
        self.app_canvas.configure(scrollregion=self.app_canvas.bbox("all"))

    def _scroll_main_window(self, event):
        widget = self.root.winfo_containing(event.x_root, event.y_root)
        if widget is not None and str(widget).startswith(str(self.content_input)):
            return
        if getattr(event, "num", None) == 4:
            self.app_canvas.yview_scroll(-1, "units")
        elif getattr(event, "num", None) == 5:
            self.app_canvas.yview_scroll(1, "units")
        else:
            direction = -1 if event.delta > 0 else 1
            self.app_canvas.yview_scroll(direction, "units")
        return "break"

    def _scroll_content(self, event):
        if getattr(event, "num", None) == 4:
            self.content_input.yview_scroll(-1, "units")
        elif getattr(event, "num", None) == 5:
            self.content_input.yview_scroll(1, "units")
        else:
            direction = -1 if event.delta > 0 else 1
            self.content_input.yview_scroll(direction, "units")
        return "break"

    def _on_content_changed(self, _event=None):
        if self.content_input.edit_modified():
            self._invalidate_preview()
            self.content_input.edit_modified(False)

    def _invalidate_preview(self, _event=None):
        self.generated_image = None
        self.save_button.configure(state="disabled")
        self.preview_photo = None
        self.preview_label.configure(image="", text="Update the preview to apply your changes.")

    def _choose_fill_color(self):
        chosen = colorchooser.askcolor(color=self.fill_color, title="Choose foreground color", parent=self.root)[1]
        if chosen:
            self.fill_color = chosen
            self.fill_button.configure(text="Foreground: " + chosen)
            self._invalidate_preview()

    def _choose_back_color(self):
        chosen = colorchooser.askcolor(color=self.back_color, title="Choose background color", parent=self.root)[1]
        if chosen:
            self.back_color = chosen
            self.back_button.configure(text="Background: " + chosen)
            self._invalidate_preview()

    def generate(self):
        content = self.content_input.get("1.0", "end-1c").strip()
        if not content:
            messagebox.showwarning("Content required", "Enter a link or text before generating a QR code.", parent=self.root)
            self.status.configure(text="Please enter some content.")
            return

        if self.fill_color is None or self.back_color is None:
            messagebox.showwarning(
                "Choose QR colors",
                "Choose both a foreground color and a background color before generating the QR code.",
                parent=self.root,
            )
            self.status.configure(text="Choose a foreground and background color first.")
            return

        try:
            box_size = int(self.box_size.get())
            if not 1 <= box_size <= 50:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid box size", "Enter a whole number from 1 to 50.", parent=self.root)
            self.status.configure(text="Box size must be a whole number from 1 to 50.")
            return

        try:
            qr = qrcode.QRCode(box_size=box_size, border=5)
            qr.add_data(content)
            qr.make(fit=True)
            image = qr.make_image(fill_color=self.fill_color, back_color=self.back_color).convert("RGB")

            preview = image.copy()
            preview.thumbnail((PREVIEW_LIMIT, PREVIEW_LIMIT), Image.Resampling.LANCZOS)
            self.preview_photo = ImageTk.PhotoImage(preview)
            self.preview_label.configure(image=self.preview_photo, text="")
            self.generated_image = image
            self.save_button.configure(state="normal")
            self.status.configure(text=f"Preview ready ({image.width} × {image.height} pixels). Choose Save PNG when ready.")
        except Exception as exc:
            self.generated_image = None
            self.save_button.configure(state="disabled")
            self.status.configure(text="Could not generate the QR code.")
            messagebox.showerror("QR generation failed", f"The QR code could not be generated.\n\n{exc}", parent=self.root)

    def save(self):
        if self.generated_image is None:
            messagebox.showwarning("Preview needed", "Generate a preview before saving.", parent=self.root)
            return

        path = filedialog.asksaveasfilename(
            parent=self.root,
            title="Save QR code",
            defaultextension=".png",
            initialfile="qrcode.png",
            filetypes=(("PNG image", "*.png"),),
        )
        if not path:
            return

        try:
            self.generated_image.save(path, format="PNG")
            self.status.configure(text=f"QR code saved to {path}")
            messagebox.showinfo("Saved", "Your QR code was saved successfully.", parent=self.root)
        except Exception as exc:
            self.status.configure(text="Could not save the QR code.")
            messagebox.showerror("Save failed", f"The QR code could not be saved.\n\n{exc}", parent=self.root)


def main():
    root = tk.Tk()
    QRCodeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
