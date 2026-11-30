import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3

# Criar o banco de dados e a tabela de clientes.
conn = sqlite3.connect("clientes.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL,
        telefone TEXT NOT NULL
    )
""")
conn.commit()


def limpar_formulario():
    entry_nome.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_telefone.delete(0, tk.END)
    entry_nome.focus_set()


def salvar_cliente():
    nome = entry_nome.get().strip()
    email = entry_email.get().strip()
    telefone = entry_telefone.get().strip()

    if not nome or not email or not telefone:
        messagebox.showwarning("Atenção", "Todos os campos devem ser preenchidos!")
        return

    try:
        cursor.execute(
            "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
            (nome, email, telefone)
        )
        conn.commit()
    except sqlite3.Error as erro:
        conn.rollback()
        messagebox.showerror("Erro", f"Não foi possível salvar o cliente: {erro}")
        return

    messagebox.showinfo("Sucesso", "Cliente salvo com sucesso!")
    limpar_formulario()


def visualizar_clientes():
    try:
        cursor.execute("SELECT id, nome, email, telefone FROM clientes ORDER BY id")
        clientes = cursor.fetchall()
    except sqlite3.Error as erro:
        messagebox.showerror("Erro", f"Não foi possível consultar os clientes: {erro}")
        return

    janela_visualizacao = tk.Toplevel(janela)
    janela_visualizacao.title("Clientes Cadastrados")
    janela_visualizacao.geometry("750x300")

    colunas = ("ID", "Nome", "Email", "Telefone")
    tree = ttk.Treeview(janela_visualizacao, columns=colunas, show="headings")
    for coluna in colunas:
        tree.heading(coluna, text=coluna)
        tree.column(coluna, width=200 if coluna == "Email" else 160)
    tree.column("ID", width=60, anchor="center")

    barra = ttk.Scrollbar(janela_visualizacao, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=barra.set)
    barra.pack(side=tk.RIGHT, fill=tk.Y)
    tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    for cliente in clientes:
        tree.insert("", tk.END, values=cliente)


janela = tk.Tk()
janela.title("Cadastro de Clientes")
janela.resizable(False, False)

# Campos do formulário.
tk.Label(janela, text="Nome:").grid(row=0, column=0, padx=10, pady=10, sticky="e")
entry_nome = tk.Entry(janela, width=35)
entry_nome.grid(row=0, column=1, padx=10, pady=10)

tk.Label(janela, text="Email:").grid(row=1, column=0, padx=10, pady=10, sticky="e")
entry_email = tk.Entry(janela, width=35)
entry_email.grid(row=1, column=1, padx=10, pady=10)

tk.Label(janela, text="Telefone:").grid(row=2, column=0, padx=10, pady=10, sticky="e")
entry_telefone = tk.Entry(janela, width=35)
entry_telefone.grid(row=2, column=1, padx=10, pady=10)

botoes = tk.Frame(janela)
botoes.grid(row=3, column=0, columnspan=2, pady=10)
tk.Button(botoes, text="Salvar", command=salvar_cliente).pack(side=tk.LEFT, padx=5)
tk.Button(botoes, text="Limpar", command=limpar_formulario).pack(side=tk.LEFT, padx=5)
tk.Button(botoes, text="Visualizar Clientes", command=visualizar_clientes).pack(side=tk.LEFT, padx=5)

entry_nome.focus_set()
try:
    janela.mainloop()
finally:
    conn.close()
