import tkinter as tk
from tkinter import messagebox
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

entry_nome.focus_set()
try:
    janela.mainloop()
finally:
    conn.close()
