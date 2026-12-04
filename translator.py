import tkinter as tk
from tkinter import ttk, messagebox
import requests
from deep_translator import GoogleTranslator

# Language names shown in the dropdown -> codes the translator understands
LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Arabic": "ar",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Russian": "ru",
    "Urdu": "ur",
}
TARGETS = [name for name in LANGUAGES if name != "Auto Detect"]


def google_method_1(text, source, target):
    """Direct call to Google's free translate endpoint."""
    response = requests.get(
        "https://translate.googleapis.com/translate_a/single",
        params={"client": "gtx", "sl": source, "tl": target, "dt": "t", "q": text},
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=15,
    )
    response.raise_for_status()
    data = response.json()
    return "".join(part[0] for part in data[0] if part[0])


def google_method_2(text, source, target):
    """Same service, through the deep-translator library."""
    return GoogleTranslator(source=source, target=target).translate(text)


def translate_text():
    text = input_box.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Empty", "Please enter some text first.")
        return

    source = LANGUAGES[source_var.get()]
    target = LANGUAGES[target_var.get()]

    result = None
    errors = []
    for method in (google_method_1, google_method_2):
        try:
            result = method(text, source, target)
            if result:
                break
        except Exception as error:
            errors.append(str(error)[:150])

    if not result:
        messagebox.showerror(
            "Error",
            "Translation failed. Please check your internet and try again.\n\n"
            + "\n".join(errors),
        )
        return

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, result)
    output_box.config(state="disabled")


def copy_text():
    root.clipboard_clear()
    root.clipboard_append(output_box.get("1.0", tk.END).strip())
    messagebox.showinfo("Copied", "Translation copied to clipboard.")


# ---------- Window ----------
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("520x540")

tk.Label(root, text="Language Translation Tool", font=("Arial", 16, "bold")).pack(pady=10)

# Language pickers
row = tk.Frame(root)
row.pack(pady=5)
source_var = tk.StringVar(value="Auto Detect")
target_var = tk.StringVar(value="Hindi")
ttk.Combobox(row, textvariable=source_var, values=list(LANGUAGES), state="readonly", width=15).grid(row=0, column=0, padx=5)
tk.Label(row, text="→").grid(row=0, column=1)
ttk.Combobox(row, textvariable=target_var, values=TARGETS, state="readonly", width=15).grid(row=0, column=2, padx=5)

# Input
tk.Label(root, text="Enter text:").pack(anchor="w", padx=15)
input_box = tk.Text(root, height=8, wrap="word")
input_box.pack(padx=15, pady=5, fill="x")

tk.Button(root, text="Translate", command=translate_text, bg="#4CAF50", fg="white", width=15).pack(pady=8)

# Output
tk.Label(root, text="Translation:").pack(anchor="w", padx=15)
output_box = tk.Text(root, height=8, wrap="word", state="disabled", bg="#f0f0f0")
output_box.pack(padx=15, pady=5, fill="x")

tk.Button(root, text="Copy", command=copy_text, width=15).pack(pady=5)

root.mainloop()
