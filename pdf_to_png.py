
import tkinter as tk
from tkinter import filedialog, messagebox
import fitz  # PyMuPDF
import os

class PDFConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF para PNG Converter")
        self.root.geometry("500x350")
        
        # Variáveis
        self.source_file = tk.StringVar()
        self.dest_folder = tk.StringVar()
        self.dpi_var = tk.StringVar(value="300")
        
        self.create_widgets()

    def create_widgets(self):
        # Frame principal com padding
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(expand=True, fill='both')

        # === Seleção de Arquivo ===
        tk.Label(main_frame, text="Arquivo PDF de Origem:").pack(anchor='w')
        
        source_frame = tk.Frame(main_frame)
        source_frame.pack(fill='x', pady=(5, 15))
        
        tk.Entry(source_frame, textvariable=self.source_file, width=50).pack(side='left', fill='x', expand=True)
        tk.Button(source_frame, text="Browse", command=self.select_file).pack(side='right', padx=(5, 0))

        # === Seleção de Destino ===
        tk.Label(main_frame, text="Pasta de Destino (Padrão: Mesma do arquivo):").pack(anchor='w')
        
        dest_frame = tk.Frame(main_frame)
        dest_frame.pack(fill='x', pady=(5, 15))
        
        tk.Entry(dest_frame, textvariable=self.dest_folder, width=50).pack(side='left', fill='x', expand=True)
        tk.Button(dest_frame, text="Browse", command=self.select_dest).pack(side='right', padx=(5, 0))

        # === Qualidade (DPI) ===
        tk.Label(main_frame, text="Qualidade / DPI (Padrão: 300 - Recomendado para impressão):").pack(anchor='w')
        dpi_frame = tk.Frame(main_frame)
        dpi_frame.pack(fill='x', pady=(5, 15))
        tk.Entry(dpi_frame, textvariable=self.dpi_var, width=20).pack(side='left')

        # === Botão Converter ===
        tk.Button(main_frame, text="CONVERTER PARA PNG", command=self.convert, 
                 bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), height=2).pack(fill='x', pady=10)

        # Status Label
        self.status_label = tk.Label(main_frame, text="Pronto", fg="gray")
        self.status_label.pack()

    def select_file(self):
        filename = filedialog.askopenfilename(
            title="Selecione o arquivo PDF",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if filename:
            self.source_file.set(filename)
            # Define o diretório de destino padrão se estiver vazio
            if not self.dest_folder.get():
                self.dest_folder.set(os.path.dirname(filename))

    def select_dest(self):
        folder = filedialog.askdirectory(title="Selecione a pasta de destino")
        if folder:
            self.dest_folder.set(folder)

    def convert(self):
        source = self.source_file.get()
        dest = self.dest_folder.get()

        if not source or not os.path.exists(source):
            messagebox.showerror("Erro", "Por favor, selecione um arquivo PDF válido.")
            return

        if not dest:
            dest = os.path.dirname(source)

        try:
            self.status_label.config(text="Convertendo...", fg="blue")
            self.root.update()

            doc = fitz.open(source)
            pdf_name = os.path.splitext(os.path.basename(source))[0]

            # Calcular zoom baseado no DPI
            try:
                dpi = int(self.dpi_var.get())
                if dpi <= 0: raise ValueError
            except ValueError:
                dpi = 300
                messagebox.showwarning("Aviso", "DPI inválido. Usando padrão 300.")
            
            zoom = dpi / 72
            mat = fitz.Matrix(zoom, zoom)

            for i, page in enumerate(doc):
                pix = page.get_pixmap(matrix=mat)
                output_filename = f"{pdf_name}_page_{i+1}.png"
                output_path = os.path.join(dest, output_filename)
                pix.save(output_path)
            
            self.status_label.config(text="Conversão Concluída!", fg="green")
            messagebox.showinfo("Sucesso", f"Conversão concluída!\nArquivos salvos em: {dest}")
            self.status_label.config(text="Pronto", fg="gray")

        except Exception as e:
            self.status_label.config(text="Erro", fg="red")
            messagebox.showerror("Erro", f"Ocorreu um erro durante a conversão:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFConverterApp(root)
    root.mainloop()
