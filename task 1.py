import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyttsx3
import pyperclip

class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CodeAlpha Language Translator")
        self.root.geometry("600x500")
        
        # Initialize Text-to-Speech engine
        self.tts_engine = pyttsx3.init()
        
        # Available languages mapping
        self.languages = GoogleTranslator().get_supported_languages(as_dict=True)
        self.lang_names = list(self.languages.keys())
        
        self.setup_ui()

    def setup_ui(self):
        # Top Frame for Language Selection
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10)

        tk.Label(top_frame, text="Source Language:").grid(row=0, column=0, padx=5)
        self.source_lang = ttk.Combobox(top_frame, values=["auto"] + self.lang_names, state="readonly")
        self.source_lang.set("auto")
        self.source_lang.grid(row=0, column=1, padx=5)

        tk.Label(top_frame, text="Target Language:").grid(row=0, column=2, padx=5)
        self.target_lang = ttk.Combobox(top_frame, values=self.lang_names, state="readonly")
        self.target_lang.set("spanish")
        self.target_lang.grid(row=0, column=3, padx=5)

        # Input Text Area
        tk.Label(self.root, text="Enter Text:").pack()
        self.input_text = tk.Text(self.root, height=8, width=65)
        self.input_text.pack(pady=5)

        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        translate_btn = tk.Button(btn_frame, text="Translate", command=self.translate_text, bg="lightblue")
        translate_btn.grid(row=0, column=0, padx=10)

        copy_btn = tk.Button(btn_frame, text="Copy Output", command=self.copy_text)
        copy_btn.grid(row=0, column=1, padx=10)

        tts_btn = tk.Button(btn_frame, text="Read Output (TTS)", command=self.speak_text)
        tts_btn.grid(row=0, column=2, padx=10)

        # Output Text Area
        tk.Label(self.root, text="Translated Text:").pack()
        self.output_text = tk.Text(self.root, height=8, width=65, state="disabled")
        self.output_text.pack(pady=5)

    def translate_text(self):
        text_to_translate = self.input_text.get("1.0", tk.END).strip()
        if not text_to_translate:
            messagebox.showwarning("Warning", "Please enter text to translate.")
            return

        src = "auto" if self.source_lang.get() == "auto" else self.languages[self.source_lang.get()]
        dest = self.languages[self.target_lang.get()]

        try:
            translator = GoogleTranslator(source=src, target=dest)
            translated = translator.translate(text_to_translate)
            
            self.output_text.config(state="normal")
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, translated)
            self.output_text.config(state="disabled")
        except Exception as e:
            messagebox.showerror("Error", f"Translation failed: {e}")

    def copy_text(self):
        translated_text = self.output_text.get("1.0", tk.END).strip()
        if translated_text:
            pyperclip.copy(translated_text)
            messagebox.showinfo("Success", "Copied to clipboard!")

    def speak_text(self):
        translated_text = self.output_text.get("1.0", tk.END).strip()
        if translated_text:
            self.tts_engine.say(translated_text)
            self.tts_engine.runAndWait()

if __name__ == "__main__":
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()