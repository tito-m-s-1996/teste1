import tkinter as tk

# Criar a janela principal
# tk.Tk() — cria a janela principal. Só existe uma por programa.
janela = tk.Tk()

# Configurar a janela
janela.title("Caixa Multibanco")   #Título da janela - define o texto na barra do topo.
janela.geometry("400x300")          #Largura x Altura em pixels - define o tamanho inicial em píxeis.

# Um Label é simplesmente texto que aparece na janela
titulo = tk.Label(janela, text="💳 Caixa Multibanco", font=("Arial", 18, "bold"))
titulo.pack(pady=10)  # pady = espaço vertical à volta do elemento

# Label para mostrar o saldo
label_saldo = tk.Label(janela, text="Saldo: 0€", font=("Arial", 14))
label_saldo.pack(pady=5)

# Variável do Tkinter para guardar o saldo (em vez de uma variável normal)
saldo = tk.DoubleVar()
#tk.DoubleVar() - variável especial do Tkinter para números decimais.

# Label a pedir o saldo inicial
label_input = tk.Label(janela, text="Indique o seu saldo inicial:")
label_input.pack(pady=5)

# Campo onde o utilizador escreve
entry_valor = tk.Entry(janela, font=("Arial", 12)) # tk.Entry(...) — campo onde o utilizador escreve.  
entry_valor.pack(pady=5)

# Função que é chamada quando o botão é clicado
def confirmar_saldo():
    valor = float(entry_valor.get())   # .get() lê o que está escrito no Entry
    saldo.set(valor)                   # .set() define o valor da variável
    label_saldo.config(text=f"Saldo: {saldo.get()}€")  # atualiza o texto do Label
    # .config(...) — atualiza as propriedades de um elemento já criado, neste caso o texto do label_saldo.

# Botão
botao = tk.Button(janela, text="Confirmar", command=confirmar_saldo)
botao.pack(pady=10)
#tk.Button(..., command=confirmar_saldo) — cria um botão. O command define qual função é chamada quando clicas.

# --- Funções dos botões ---
def consultar():
    label_saldo.config(text=f"Saldo: {saldo.get()}€")

def levantar():
    valor = float(entry_valor.get())
    if saldo.get() >= valor:
        saldo.set(saldo.get() - valor)
        label_saldo.config(text=f"Saldo: {saldo.get()}€")
    else:
        label_saldo.config(text="Saldo Insuficiente!")

def adicionar():
    valor = float(entry_valor.get())
    saldo.set(saldo.get() + valor)
    label_saldo.config(text=f"Saldo: {saldo.get()}€")

def sair():
    janela.destroy()  #janela.destroy() — fecha e termina a janela.

# --- Frame para organizar os botões em linha ---
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=10)

#tk.Frame(janela) — um "contentor" invisível dentro da janela. Serve para agrupar elementos e organizá-los juntos.

tk.Button(frame_botoes, text="Consultar", width=10, command=consultar).grid(row=0, column=0, padx=5)
tk.Button(frame_botoes, text="Levantar",  width=10, command=levantar).grid(row=0, column=1, padx=5)
tk.Button(frame_botoes, text="Adicionar", width=10, command=adicionar).grid(row=0, column=2, padx=5)
tk.Button(frame_botoes, text="Sair",      width=10, command=sair).grid(row=0, column=3, padx=5)

#.grid(row=0, column=0) 
# em vez de .pack(), o .grid() organiza os elementos numa grelha de linhas e colunas. Muito útil para alinhar botões lado a lado.
# padx=5 — espaço horizontal entre os botões.
# width=10 — largura do botão em caracteres.



#Iniciar o loop da janela (mantém a janela aberta)
#inicia o "loop de eventos". Isto é o que mantém a janela aberta e à espera de cliques, teclas, etc. 
#Tem de ser sempre a última linha. 
janela.mainloop() 