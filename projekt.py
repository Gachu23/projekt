import tkinter as tk
from tkinter import ttk
import funkcje


class TranslatorGUI:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Translator projekt python Gach Fedak")
        self.root.geometry("1200x750")
        self.root.configure(bg="#f1f3f4")

        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(2, weight=1)

        # Mapowanie języków na waluty
        self.language_to_currency = {
            "Polski": "PLN",
            "English": "GBP",
            "Deutsch": "EUR",
            "Français": "EUR"
        }

        self.languages = ["Polski", "English", "Deutsch", "Français"]

        self.create_widgets()
        self.update_currency_labels()

    # ==================== LANGUAGE METHODS ====================

    def swap_languages(self):
        """Zamienia języki źródłowy i docelowy"""
        src = self.source_language.get()
        trg = self.target_language.get()

        self.source_language.set(trg)
        self.target_language.set(src)
        
        self.update_currency_labels()

    def update_currency_labels(self):
        """Aktualizuje etykiety walut na podstawie wybranych języków"""
        src_currency = self.language_to_currency.get(self.source_language.get(), "PLN")
        trg_currency = self.language_to_currency.get(self.target_language.get(), "EUR")
        
        self.source_currency_label.config(text=src_currency)
        self.target_currency_label.config(text=trg_currency)

    # ==================== CURRENCY METHODS ====================

    def convert_currency(self, event=None):
        """Konwersja waluty"""
        try:
            amount = self.currency_input.get().strip()
            if not amount:
                self.currency_output.delete(0, tk.END)
                return
                
            amount_float = float(amount)
            
            src_currency = self.language_to_currency.get(self.source_language.get(), "PLN")
            trg_currency = self.language_to_currency.get(self.target_language.get(), "EUR")
            
            # TODO: Podłączyć API
            # converted = funkcje.convert_currency_api(amount_float, src_currency, trg_currency)
            
            # Tymczasowo - przykładowa konwersja
            converted = amount_float * 0.23
            
            self.currency_output.delete(0, tk.END)
            self.currency_output.insert(0, f"{converted:.2f}")
            
        except ValueError:
            self.currency_output.delete(0, tk.END)
            self.currency_output.insert(0, "Invalid input")

    # ==================== WIDGET CREATION METHODS ====================

    def create_combobox_style(self):
        """Konfiguracja stylu Combobox"""
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure(
            "Language.TCombobox",
            font=("Segoe UI", 12),
            padding=8,
            fieldbackground="#FFFFFF",
            background="#4285F4",
            borderwidth=2,
            relief="solid"
        )
        
        style.map("Language.TCombobox",
            fieldbackground=[('readonly', '#FFFFFF')],
            selectbackground=[('readonly', '#4285F4')],
            selectforeground=[('readonly', 'white')]
        )

    def create_title(self):
        """Tworzenie tytułu"""
        title = tk.Label(
            self.root,
            text="Translate your text with us.",
            font=("Segoe UI", 24, "bold"),
            bg="#f1f3f4",
            fg="#202124"
        )
        title.grid(row=0, column=0, columnspan=2, pady=20)

    def create_language_bar(self):
        """Tworzenie paska wyboru języków"""
        language_frame = tk.Frame(
            self.root, 
            bg="#f1f3f4",
            relief="flat"
        )
        language_frame.grid(row=1, column=0, columnspan=2, pady=15)

        # Source language
        source_frame = tk.Frame(language_frame, bg="#f1f3f4")
        source_frame.pack(side="left", padx=15)
        
        source_label = tk.Label(
            source_frame,
            text="From:",
            font=("Segoe UI", 10),
            bg="#f1f3f4",
            fg="#5f6368"
        )
        source_label.pack(anchor="w", padx=2)
        
        self.source_language = ttk.Combobox(
            source_frame,
            values=self.languages,
            state="readonly",
            style="Language.TCombobox",
            width=18
        )
        self.source_language.set("Polski")
        self.source_language.pack()
        self.source_language.bind("<<ComboboxSelected>>", lambda e: self.update_currency_labels())

        # Swap button
        swap_button = tk.Button(
            language_frame,
            text="⇄",
            font=("Segoe UI", 16, "bold"),
            bg="#4285F4",
            fg="white",
            activebackground="#3367D6",
            activeforeground="white",
            bd=4,
            relief="raised",
            width=3,
            height=1,
            cursor="hand2",
            command=self.swap_languages
        )
        swap_button.pack(side="left", padx=20, pady=20)

        # Target language
        target_frame = tk.Frame(language_frame, bg="#f1f3f4")
        target_frame.pack(side="left", padx=15)
        
        target_label = tk.Label(
            target_frame,
            text="To:",
            font=("Segoe UI", 10),
            bg="#f1f3f4",
            fg="#5f6368"
        )
        target_label.pack(anchor="w", padx=2)
        
        self.target_language = ttk.Combobox(
            target_frame,
            values=self.languages,
            state="readonly",
            style="Language.TCombobox",
            width=18
        )
        self.target_language.set("English")
        self.target_language.pack()
        self.target_language.bind("<<ComboboxSelected>>", lambda e: self.update_currency_labels())

    def create_text_input(self):
        """Tworzenie pola wejścia tekstu"""
        self.input_frame = tk.Frame(
            self.root,
            bg="#dadce0",
            padx=2,
            pady=2,
            bd=3
        )
        self.input_frame.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")

        self.text_input = tk.Text(
            self.input_frame,
            font=("Segoe UI", 16),
            wrap="word",
            bd=0
        )
        self.text_input.pack(fill="both", expand=True)
        
        # Focus effects
        self.text_input.bind("<FocusIn>", lambda e: funkcje.focus_in(self.input_frame))
        self.text_input.bind("<FocusOut>", lambda e: funkcje.focus_out(self.input_frame))

    def create_text_output(self):
        """Tworzenie pola wyjścia tekstu"""
        self.output_frame = tk.Frame(
            self.root,
            bg="#dadce0",
            padx=2,
            pady=2,
            bd=3
        )
        self.output_frame.grid(row=2, column=1, padx=20, pady=10, sticky="nsew")

        self.text_output = tk.Text(
            self.output_frame,
            font=("Segoe UI", 16),
            wrap="word",
            bd=0
        )
        self.text_output.pack(fill="both", expand=True)
        
        # Focus effects
        self.text_output.bind("<FocusIn>", lambda e: funkcje.focus_in(self.output_frame))
        self.text_output.bind("<FocusOut>", lambda e: funkcje.focus_out(self.output_frame))

    def create_currency_converter(self):
        """Tworzenie konwertera walut"""
        currency_main_frame = tk.Frame(
            self.root,
            bg="#f1f3f4"
        )
        currency_main_frame.grid(row=3, column=0, columnspan=2, pady=15, padx=20)

        # Title
        currency_title = tk.Label(
            currency_main_frame,
            text="💱 Currency Converter",
            font=("Segoe UI", 18, "bold"),
            bg="#f1f3f4",
            fg="#202124"
        )
        currency_title.pack(pady=(0, 15))

        # Container
        currency_container = tk.Frame(
            currency_main_frame,
            bg="#dadce0",
            bd=0
        )
        currency_container.pack()

        currency_frame = tk.Frame(
            currency_container,
            bg="#FFFFFF",
            relief="raised",
            bd=3
        )
        currency_frame.pack(padx=3, pady=3)

        # Input currency
        self._create_currency_input(currency_frame)

        # Conversion button
        equals_button = tk.Button(
            currency_frame,
            text="→",
            font=("Segoe UI", 16, "bold"),
            bg="#34A853",
            fg="white",
            activebackground="#2d8e47",
            activeforeground="white",
            bd=4,
            relief="raised",
            width=3,
            height=1,
            cursor="hand2",
            command=self.convert_currency
        )
        equals_button.pack(side="left", padx=20)

        # Output currency
        self._create_currency_output(currency_frame)

    def _create_currency_input(self, parent):
        """Tworzenie inputu walut"""
        currency_input_frame = tk.Frame(parent, bg="#FFFFFF")
        currency_input_frame.pack(side="left", padx=25, pady=20)

        currency_input_label = tk.Label(
            currency_input_frame,
            text="Amount:",
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg="#5f6368"
        )
        currency_input_label.pack(anchor="w", pady=(0, 5))

        self.source_currency_label = tk.Label(
            currency_input_frame,
            text="PLN",
            font=("Segoe UI", 14, "bold"),
            bg="#FFFFFF",
            fg="#4285F4"
        )
        self.source_currency_label.pack(anchor="w")

        input_entry_frame = tk.Frame(
            currency_input_frame,
            bg="#dadce0",
            bd=2,
            relief="solid"
        )
        input_entry_frame.pack(pady=5)

        self.currency_input = tk.Entry(
            input_entry_frame,
            font=("Segoe UI", 16),
            width=18,
            bd=0,
            bg="#FFFFFF"
        )
        self.currency_input.pack(padx=2, pady=2)
        self.currency_input.bind("<KeyRelease>", self.convert_currency)

    def _create_currency_output(self, parent):
        """Tworzenie outputu walut"""
        currency_output_frame = tk.Frame(parent, bg="#FFFFFF")
        currency_output_frame.pack(side="left", padx=25, pady=20)

        currency_output_label = tk.Label(
            currency_output_frame,
            text="Converted:",
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg="#5f6368"
        )
        currency_output_label.pack(anchor="w", pady=(0, 5))

        self.target_currency_label = tk.Label(
            currency_output_frame,
            text="GBP",
            font=("Segoe UI", 14, "bold"),
            bg="#FFFFFF",
            fg="#34A853"
        )
        self.target_currency_label.pack(anchor="w")

        output_entry_frame = tk.Frame(
            currency_output_frame,
            bg="#dadce0",
            bd=2,
            relief="solid"
        )
        output_entry_frame.pack(pady=5)

        self.currency_output = tk.Entry(
            output_entry_frame,
            font=("Segoe UI", 16, "bold"),
            width=18,
            bd=0,
            bg="#f8f9fa",
            fg="#34A853",
            state="normal"
        )
        self.currency_output.pack(padx=2, pady=2)

    def create_buttons(self):
        """Tworzenie przycisków"""
        # Translate button
        translate_button = tk.Button(
            self.root,
            text="Translate",
            font=("Segoe UI", 14, "bold"),
            bg="#4285F4",
            fg="white",
            bd=4,
            relief="raised",
            cursor="hand2",
            command=lambda: funkcje.click(
                self.text_input,
                self.text_output
            )
        )
        translate_button.grid(row=4, column=0, columnspan=2, pady=15)

        # Open file button
        open_button = tk.Button(
            self.root,
            text="📁 Open File",
            font=("Segoe UI", 12, "bold"),
            bg="#34A853",
            fg="white",
            bd=4,
            relief="raised",
            cursor="hand2",
            command=lambda: funkcje.open_file(self.text_input)
        )
        open_button.grid(row=5, column=0, pady=10)

        # Save file button
        save_button = tk.Button(
            self.root,
            text="💾 Save Output",
            font=("Segoe UI", 12, "bold"),
            bg="#FBBC05",
            fg="white",
            bd=4,
            relief="raised",
            cursor="hand2",
            command=lambda: funkcje.save_file(self.text_output)
        )
        save_button.grid(row=5, column=1, pady=10)

    # ==================== MAIN WIDGET CREATION ====================

    def create_widgets(self):
        """Tworzenie wszystkich widgetów"""
        self.create_combobox_style()
        self.create_title()
        self.create_language_bar()
        self.create_text_input()
        self.create_text_output()
        self.create_currency_converter()
        self.create_buttons()

    def run(self):
        """Uruchomienie aplikacji"""
        self.root.mainloop()


if __name__ == "__main__":
    app = TranslatorGUI()
    app.run()