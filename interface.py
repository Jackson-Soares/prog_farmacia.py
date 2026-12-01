import tkinter as tk

janela = tk.Tk()
janela.title("Sistema de Vendas - Farmáica")
janela.minsize(500, 400)
janela.state("zoomed")

largura = 600
altura = 450

x = (janela.winfo_screenwidth() - largura) // 2
y = (janela.winfo_screenheight() - altura) // 2

janela.geometry(f"{largura}x{altura}+{x}+{y}")

titulo = tk.Label(janela, text="Boas-vindas ao FarmaX!", font=("Arial", 20, "bold"))
titulo.pack(pady=20)

aviso = tk.Label(janela, text="Cadastro de Produtos")
aviso.pack()

formulario = tk.Frame(janela)          # caixa para agrupar o formulário
formulario.pack(padx=20, pady=10)

label_codigo = tk.Label(formulario, text="Código de barras:")
label_codigo.grid(row=0, column=0, sticky="w", pady=5)
entry_codigo = tk.Entry(formulario, width=30)
entry_codigo.grid(row=0, column=1, pady=5)

label_descricao = tk.Label(formulario, text="Descrição:")
label_descricao.grid(row=1, column=0, sticky="w", pady=5)
entry_descricao = tk.Entry(formulario, width=30)
entry_descricao.grid(row=1, column=1, pady=5)

label_validade = tk.Label(formulario, text="Validade:")
label_validade.grid(row=2, column=0, sticky="w", pady=5)
entry_validade = tk.Entry(formulario, width=30)
entry_validade.grid(row=2, column=1, pady=5)

label_preco = tk.Label(formulario, text="Preço:")
label_preco.grid(row=3, column=0, sticky="w", pady=5)
entry_preco = tk.Entry(formulario, width=30)
entry_preco.grid(row=3, column=1, pady=5)

label_estoque = tk.Label(formulario, text="Estoque:")
label_estoque.grid(row=4, column=0, sticky="w", pady=5)
entry_estoque = tk.Entry(formulario, width=30)
entry_estoque.grid(row=4, column=1, pady=5)

label_indicacao = tk.Label(formulario, text="Indicação:")
label_indicacao.grid(row=5, column=0, sticky="w", pady=5)
entry_indicacao = tk.Entry(formulario, width=30)
entry_indicacao.grid(row=5, column=1, pady=5)

label_posologia = tk.Label(formulario, text="Posologia:")
label_posologia.grid(row=6, column=0, sticky="w", pady=5)
entry_posologia = tk.Entry(formulario, width=30)
entry_posologia.grid(row=6, column=1, pady=5)

label_contraindicacao = tk.Label(formulario, text="Contraindicação:")
label_contraindicacao.grid(row=7, column=0, sticky="w", pady=5)
entry_contraindicacao = tk.Entry(formulario, width=30)
entry_contraindicacao.grid(row=7, column=1, pady=5)

def cadastrar_produto():
    codigo = entry_codigo.get().strip()
    descricao = entry_descricao.get().strip()
    validade = entry_validade.get().strip()
    preco = entry_preco.get().strip()
    estoque = entry_estoque.get().strip()
    indicacao = entry_indicacao.get().strip()
    posologia = entry_posologia.get().strip()
    contraindicacao = entry_contraindicacao.get().strip()
       
    print("Código digitado:", codigo)
    print("Descrição digitada:", descricao)
    print("Validade digitada:", validade)
    print("Preço digitado:", preco)
    print("Estoque digitado:", estoque)
    print("Indicação digitada:", indicacao)
    print("Posologia digitada:", posologia)
    print("Contraindicação digitada:", contraindicacao)

    codigo = entry_codigo.delete(0, tk.END)
    descricao = entry_descricao.delete(0, tk.END)
    validade = entry_validade.delete(0, tk.END)
    preco = entry_preco.delete(0, tk.END)
    estoque = entry_estoque.delete(0, tk.END)
    indicacao = entry_indicacao.delete(0, tk.END)
    posologia = entry_posologia.delete(0, tk.END)
    contraindicacao = entry_contraindicacao.delete(0, tk.END)
    entry_codigo.focus_set()

botao = tk.Button(formulario, text="Cadastrar", command=cadastrar_produto)
botao.grid(row=8, column=0, columnspan=2, pady=15)

janela.mainloop()
