import tkinter as tk
from tkinter import messagebox, ttk, simpledialog

from dados import (
    carregar_dados,
    adicionar_pessoa,
    editar_pessoa,
    excluir_pessoa,
    adicionar_presente,
    editar_status_presente,
    excluir_presente,
    STATUS_VALIDOS,
)

CREME       = "#F5F0E8"
CREME_ESCURO = "#EAE4D8"
VERDE       = "#7C8B6E"
VERDE_HOVER = "#6A7860"
TEXTO       = "#2C2C2C"
TEXTO_FRACO = "#8A8478"
PERIGO      = "#B85C5C"


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("🎁 Lista de Presentes")
        self.root.geometry("680x540")
        self.root.configure(bg=CREME)
        self.root.resizable(True, True)
        self._configurar_estilos()
        self.pessoas = carregar_dados()
        self.criar_widgets()
        self.atualizar_lista_pessoas()

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TFrame", background=CREME)
        style.configure("TLabel",
                        background=CREME,
                        foreground=TEXTO,
                        font=("Helvetica", 11))
        style.configure("Titulo.TLabel",
                        background=CREME,
                        foreground=TEXTO,
                        font=("Helvetica", 13, "bold"))
        style.configure("Fraco.TLabel",
                        background=CREME,
                        foreground=TEXTO_FRACO,
                        font=("Helvetica", 9))

        style.configure("Verde.TButton",
                        background=VERDE,
                        foreground="white",
                        font=("Helvetica", 10),
                        borderwidth=0,
                        focusthickness=0,
                        padding=(10, 6))
        style.map("Verde.TButton",
                  background=[("active", VERDE_HOVER)])

        style.configure("Sutil.TButton",
                        background=CREME_ESCURO,
                        foreground=TEXTO,
                        font=("Helvetica", 10),
                        borderwidth=0,
                        focusthickness=0,
                        padding=(10, 6))
        style.map("Sutil.TButton",
                  background=[("active", "#DDD8CE")])

        style.configure("Perigo.TButton",
                        background=PERIGO,
                        foreground="white",
                        font=("Helvetica", 10),
                        borderwidth=0,
                        focusthickness=0,
                        padding=(10, 6))
        style.map("Perigo.TButton",
                  background=[("active", "#A04848")])

    def criar_widgets(self):
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        frame = ttk.Frame(self.root, padding=(24, 20))
        frame.grid(row=0, column=0, sticky="nsew")
        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=2)
        frame.rowconfigure(1, weight=1)

        # Cabeçalho
        ttk.Label(frame, text="🎁 Lista de Presentes",
                  style="Titulo.TLabel").grid(
                  row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

        col_esq = ttk.Frame(frame)
        col_esq.grid(row=1, column=0, sticky="nsew", padx=(0, 16))
        col_esq.rowconfigure(1, weight=1)
        col_esq.columnconfigure(0, weight=1)

        ttk.Label(col_esq, text="Pessoas",
                  style="Titulo.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 6))

        self.lista_pessoas = tk.Listbox(
            col_esq,
            font=("Helvetica", 11),
            bg=CREME_ESCURO,
            fg=TEXTO,
            selectbackground=VERDE,
            selectforeground="white",
            relief="flat",
            borderwidth=0,
            highlightthickness=1,
            highlightbackground=CREME_ESCURO,
            activestyle="none",
            exportselection=False,
        )
        self.lista_pessoas.grid(row=1, column=0, sticky="nsew")
        self.lista_pessoas.bind("<<ListboxSelect>>", self.selecionar_pessoa)

        ttk.Button(col_esq, text="+ Adicionar pessoa",
                   style="Verde.TButton",
                   command=self.adicionar_pessoa_gui).grid(
                   row=2, column=0, sticky="ew", pady=(8, 2))
        ttk.Button(col_esq, text="✎ Editar",
                   style="Sutil.TButton",
                   command=self.editar_pessoa_gui).grid(
                   row=3, column=0, sticky="ew", pady=2)
        ttk.Button(col_esq, text="✕ Excluir",
                   style="Perigo.TButton",
                   command=self.excluir_pessoa_gui).grid(
                   row=4, column=0, sticky="ew", pady=2)

        col_dir = ttk.Frame(frame)
        col_dir.grid(row=1, column=1, sticky="nsew")
        col_dir.rowconfigure(1, weight=1)
        col_dir.columnconfigure(0, weight=1)

        ttk.Label(col_dir, text="Presentes",
                  style="Titulo.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 6))

        self.lista_presentes = tk.Listbox(
            col_dir,
            font=("Helvetica", 11),
            bg=CREME_ESCURO,
            fg=TEXTO,
            selectbackground=VERDE,
            selectforeground="white",
            relief="flat",
            borderwidth=0,
            highlightthickness=1,
            highlightbackground=CREME_ESCURO,
            activestyle="none",
            exportselection=False,
        )
        self.lista_presentes.grid(row=1, column=0, sticky="nsew")

        ttk.Button(col_dir, text="+ Adicionar presente",
                   style="Verde.TButton",
                   command=self.adicionar_presente_gui).grid(
                   row=2, column=0, sticky="ew", pady=(8, 2))
        ttk.Button(col_dir, text="✎ Editar status",
                   style="Sutil.TButton",
                   command=self.editar_status_gui).grid(
                   row=3, column=0, sticky="ew", pady=2)
        ttk.Button(col_dir, text="✕ Excluir presente",
                   style="Perigo.TButton",
                   command=self.excluir_presente_gui).grid(
                   row=4, column=0, sticky="ew", pady=2)

        # Rodapé
        ttk.Label(frame, text="clique numa pessoa para ver os presentes",
                  style="Fraco.TLabel").grid(
                  row=2, column=0, columnspan=2, pady=(12, 0))

    def atualizar_lista_pessoas(self):
        selecionado = self.obter_indice_selecionado(self.lista_pessoas)
        self.lista_pessoas.delete(0, tk.END)

        for pessoa in self.pessoas:
            total = len(pessoa["presentes"])
            texto = f"  {pessoa['nome']}  ({pessoa['parentesco']}) — {total} presentes"
            self.lista_pessoas.insert(tk.END, texto)

        if selecionado is not None and selecionado < len(self.pessoas):
            self.lista_pessoas.selection_set(selecionado)
            self.atualizar_lista_presentes(selecionado)
        else:
            self.lista_presentes.delete(0, tk.END)

    def atualizar_lista_presentes(self, indice_pessoa):
        self.lista_presentes.delete(0, tk.END)
        pessoa = self.pessoas[indice_pessoa]
        for presente in pessoa["presentes"]:
            self.lista_presentes.insert(
                tk.END, f"  {presente['item']}  —  {presente['status']}")

    def selecionar_pessoa(self, event=None):
        indice = self.obter_indice_selecionado(self.lista_pessoas)
        if indice is None:
            self.lista_presentes.delete(0, tk.END)
            return
        self.atualizar_lista_presentes(indice)

    def obter_indice_selecionado(self, listbox):
        selecionados = listbox.curselection()
        if not selecionados:
            return None
        return selecionados[0]

    # ── CRUD Pessoas ─────────────────────────────────────────
    def adicionar_pessoa_gui(self):
        nome = simpledialog.askstring("Nova pessoa", "Nome:")
        if not nome:
            return
        parentesco = simpledialog.askstring("Nova pessoa", "Parentesco:")
        if parentesco is None:
            return
        aniversario = simpledialog.askstring("Nova pessoa", "Aniversário (DD/MM):")
        if aniversario is None:
            return
        adicionar_pessoa(self.pessoas, nome, parentesco, aniversario)
        self.atualizar_lista_pessoas()

    def editar_pessoa_gui(self):
        indice = self.obter_indice_selecionado(self.lista_pessoas)
        if indice is None:
            messagebox.showwarning("Atenção", "Selecione uma pessoa primeiro.")
            return
        pessoa = self.pessoas[indice]
        nome = simpledialog.askstring("Editar pessoa", "Nome:", initialvalue=pessoa["nome"])
        if nome is None:
            return
        parentesco = simpledialog.askstring("Editar pessoa", "Parentesco:", initialvalue=pessoa["parentesco"])
        if parentesco is None:
            return
        aniversario = simpledialog.askstring("Editar pessoa", "Aniversário:", initialvalue=pessoa["aniversario"])
        if aniversario is None:
            return
        editar_pessoa(self.pessoas, indice, nome, parentesco, aniversario)
        self.atualizar_lista_pessoas()

    def excluir_pessoa_gui(self):
        indice = self.obter_indice_selecionado(self.lista_pessoas)
        if indice is None:
            messagebox.showwarning("Atenção", "Selecione uma pessoa primeiro.")
            return
        pessoa = self.pessoas[indice]
        confirmacao = messagebox.askyesno(
            "Excluir", f"Excluir {pessoa['nome']} e todos os presentes dela?")
        if not confirmacao:
            return
        excluir_pessoa(self.pessoas, indice)
        self.atualizar_lista_pessoas()

    # ── CRUD Presentes ───────────────────────────────────────
    def adicionar_presente_gui(self):
        indice = self.obter_indice_selecionado(self.lista_pessoas)
        if indice is None:
            messagebox.showwarning("Atenção", "Selecione uma pessoa primeiro.")
            return
        item = simpledialog.askstring("Novo presente", "Nome do presente:")
        if not item:
            return
        status = self.escolher_status()
        if status is None:
            return
        adicionar_presente(self.pessoas, indice, item, status)
        self.atualizar_lista_pessoas()

    def editar_status_gui(self):
        indice_pessoa = self.obter_indice_selecionado(self.lista_pessoas)
        if indice_pessoa is None:
            messagebox.showwarning("Atenção", "Selecione uma pessoa primeiro.")
            return
        indice_presente = self.obter_indice_selecionado(self.lista_presentes)
        if indice_presente is None:
            messagebox.showwarning("Atenção", "Selecione um presente primeiro.")
            return
        status_atual = self.pessoas[indice_pessoa]["presentes"][indice_presente]["status"]
        status = self.escolher_status(status_atual)
        if status is None:
            return
        editar_status_presente(self.pessoas, indice_pessoa, indice_presente, status)
        self.atualizar_lista_pessoas()

    def excluir_presente_gui(self):
        indice_pessoa = self.obter_indice_selecionado(self.lista_pessoas)
        if indice_pessoa is None:
            messagebox.showwarning("Atenção", "Selecione uma pessoa primeiro.")
            return
        indice_presente = self.obter_indice_selecionado(self.lista_presentes)
        if indice_presente is None:
            messagebox.showwarning("Atenção", "Selecione um presente primeiro.")
            return
        confirmacao = messagebox.askyesno("Excluir", "Excluir este presente?")
        if not confirmacao:
            return
        excluir_presente(self.pessoas, indice_pessoa, indice_presente)
        self.atualizar_lista_pessoas()

    def escolher_status(self, status_inicial=None):
        dialog = tk.Toplevel(self.root)
        dialog.title("Status do presente")
        dialog.resizable(False, False)
        dialog.configure(bg=CREME)
        dialog.grab_set()

        ttk.Label(dialog, text="Status do presente:").pack(padx=24, pady=(20, 6), anchor="w")

        combo = ttk.Combobox(dialog, values=STATUS_VALIDOS, state="readonly", width=26)
        combo.pack(padx=24, pady=(0, 16))
        combo.set(status_inicial or STATUS_VALIDOS[0])

        resultado = {"status": None}

        def confirmar():
            resultado["status"] = combo.get()
            dialog.destroy()

        def cancelar():
            dialog.destroy()

        frame_btn = ttk.Frame(dialog)
        frame_btn.pack(padx=24, pady=(0, 20), fill="x")
        frame_btn.columnconfigure(0, weight=1)
        frame_btn.columnconfigure(1, weight=1)

        ttk.Button(frame_btn, text="Confirmar",
                   style="Verde.TButton",
                   command=confirmar).grid(row=0, column=0, sticky="ew", padx=(0, 4))
        ttk.Button(frame_btn, text="Cancelar",
                   style="Sutil.TButton",
                   command=cancelar).grid(row=0, column=1, sticky="ew", padx=(4, 0))

        dialog.wait_window()
        return resultado["status"]


def main():
    root = tk.Tk()
    app = App(root)
    root.mainloop()


if __name__ == "__main__":
    main()