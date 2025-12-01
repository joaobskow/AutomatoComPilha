import tkinter as tk
from tkinter import messagebox

def caminhos(indice):
    try:
        total_estados = int(estados_var.get())
    except ValueError:
        messagebox.showerror("Erro", "Digite um número válido de estados!")
        return

    if indice > total_estados:
        messagebox.showinfo("Concluído", "Todos os caminhos foram preenchidos!")
        retornarDados()
        return

    proximo(indice)

def proximo(indice):
    janela = tk.Toplevel(root)
    janela.title(f"Caminhos - q{indice}")
    janela.geometry("300x200")

    frame = tk.Frame(janela)
    frame.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)

    entrada_var = tk.StringVar()

    tk.Label(frame, text=f"Digite o(s) caminho(s) a partir de q{indice}:").grid(
        row=0, column=0, sticky="ew", padx=5, pady=5
    )
    tk.Entry(frame, textvariable=entrada_var).grid(
        row=1, column=0, sticky="ew", padx=5, pady=5
    )

    def avancar():
        valor = entrada_var.get().strip()
        if not valor:
            messagebox.showwarning("Aviso", "Digite ao menos um caminho.")
            return

        valores = [v.strip() for v in valor.split(",") if v.strip()]
        for simbolo in valores:
            caminhosVet.append(f"q{indice},{simbolo}")

        print(f"q{indice} -> {valores}")
        janela.destroy()
        caminhos(indice + 1)

    tk.Button(frame, text="Próximo", command=avancar).grid(
        column=0, row=2, sticky="e", padx=5, pady=10
    )

def retornarDados():    
    alfabeto = alfabeto_var.get()
    try:
        estados = int(estados_var.get())
    except ValueError:
        messagebox.showerror("Erro", "Número de estados inválido!")
        return

    listaEstados = [f"q{i}" for i in range(1, estados + 1)]
    listaAlfabeto = [s.strip() for s in alfabeto.split(",") if s.strip()]

    mensagem = f"Alfabeto -> {listaAlfabeto}\nEstados -> {listaEstados}"
    messagebox.showinfo("Sucesso", mensagem)
    telaLista(caminhosVet)

def telaLista(caminhos):
    nova_janela = tk.Toplevel(root)
    nova_janela.title("Valores das Transições")
    nova_janela.geometry("400x200")

    frame = tk.Frame(nova_janela, padx=10, pady=10)
    frame.pack(fill="both", expand=True)

    entradas = {}

    for j, estado in enumerate(caminhos):
        tk.Label(frame, text=estado, borderwidth=1, relief="ridge").grid(
            row=0, column=j, sticky="nsew", padx=2, pady=2
        )
        entry = tk.Entry(frame, justify="center")
        entry.grid(row=1, column=j, sticky="nsew", padx=2, pady=2)
        entradas[estado] = entry

    def guardar():
        dados = {estado: entry.get() for estado, entry in entradas.items()}
        saveEntrada(dados)
        nova_janela.destroy()

    tk.Button(frame, text="Guardar valores", command=guardar).grid(
        column=0, row=2, columnspan=len(caminhos), sticky="nsew", padx=5, pady=5
    )

def saveEntrada(entrada):
    print("Valores salvos:")
    for estado, valor in entrada.items():
        print(f"{estado} -> {valor}")

    configurar_detalhes_finais(entrada)

        # Esta parte atende aos requisitos de execução passo-a-passo, visualização da pilha e aceitação [cite: 13, 22, 23, 24]

import tkinter as tk
from tkinter import messagebox


def configurar_detalhes_finais(transicoes):
    # Janela para configurar os detalhes finais
    janela_config = tk.Toplevel(root)
    janela_config.title("Configuração")
    janela_config.geometry("400x350")

    tk.Label(janela_config, text="Estado Inicial (ex: q1):").pack(pady=5)
    campo_inicial = tk.Entry(janela_config)
    campo_inicial.pack(pady=5)

    tk.Label(janela_config, text="Estados Finais (ex: q2, q3):").pack(pady=5)
    campo_finais = tk.Entry(janela_config)
    campo_finais.pack(pady=5)

    tk.Label(janela_config, text="Sentença de Entrada (ex: aaabbb):").pack(pady=5)
    campo_sentenca = tk.Entry(janela_config)
    campo_sentenca.pack(pady=5)
    
    tk.Label(janela_config, text="Símbolo Inicial da Pilha (opcional, ex: Z):").pack(pady=5)
    campo_pilha = tk.Entry(janela_config)
    campo_pilha.pack(pady=5)

    def acao_botao():
        # Pega os valores das caixas de texto
        inicio = campo_inicial.get().strip()
        
        # Pega os finais e separa por virgula
        texto_finais = campo_finais.get()
        lista_finais = []
        partes = texto_finais.split(",")
        for p in partes:
            lista_finais.append(p.strip())

        sentenca = campo_sentenca.get().strip()
        pilha_ini = campo_pilha.get().strip()

        # Verifica se digitou o inicio
        if inicio == "":
            messagebox.showerror("Erro", "Faltou o estado inicial.")
            return
            
        janela_config.destroy()
        # Chama a classe do simulador
        SimuladorGUI(transicoes, inicio, lista_finais, sentenca, pilha_ini)

    tk.Button(janela_config, text="Iniciar Simulação", command=acao_botao, bg="green", fg="white").pack(pady=20)

class SimuladorGUI:
    def __init__(self, transicoes_cruas, estado_ini, estados_fim, entrada, pilha_ini):
        self.janela = tk.Toplevel(root)
        self.janela.title("Simulador")
        self.janela.geometry("700x500")

        # Configurando as variaveis
        self.transicoes = self.arrumar_transicoes(transicoes_cruas) 
        self.estado_atual = estado_ini
        self.estados_finais = estados_fim
        self.entrada = entrada
        self.cabecote = 0 # Posicao na fita
        self.pilha = [] #é criada como uma lista vazia

        # Se tiver pilha inicial, coloca nela
        if pilha_ini != "":
            if pilha_ini != "@":
                self.pilha.append(pilha_ini)
        
        self.aceito = None 

        self.criar_tela()
        self.atualizar_tudo()

    def arrumar_transicoes(self, dados):
        # Transforma os dados brutos em um dicionario melhor
        tabela = {}
        for chave in dados:
            valor = dados[chave]
            
            # chave vem como "q0,a"
            # valor vem como "q1,@,A"
            
            # Separar a chave
            sep_chave = chave.split(',')
            estado_origem = sep_chave[0]
            simbolo = sep_chave[1]

            # Separar o valor
            sep_valor = valor.split(',')
            
            # Cria a chave para o dicionario (tupla)
            minha_chave = (estado_origem, simbolo)

            # Guarda os valores limpos
            tabela[minha_chave] = {
                'prox': sep_valor[0].strip(),
                'pop': sep_valor[1].strip(),
                'push': sep_valor[2].strip()
            }
            
        return tabela

    def criar_tela(self):
        # Parte de cima (Estado)
        frame1 = tk.Frame(self.janela, pady=10)
        frame1.pack(fill='x')
        self.lbl_estado = tk.Label(frame1, text="...", font=("Arial", 14, "bold"))
        self.lbl_estado.pack()

        # Parte da Fita
        frame2 = tk.Frame(self.janela, pady=10)
        frame2.pack()
        tk.Label(frame2, text="Fita:").pack(anchor="w")
        self.canvas = tk.Canvas(frame2, height=40, bg="white")
        self.canvas.pack(fill="x", padx=20)

        # Parte do meio (Pilha e Log)
        frame3 = tk.Frame(self.janela)
        frame3.pack(fill='both', expand=True)

        # Pilha (lado esquerdo)
        frame_esq = tk.Frame(frame3)
        frame_esq.pack(side="left", fill="y", padx=10)
        tk.Label(frame_esq, text="Pilha:").pack()
        self.box_pilha = tk.Listbox(frame_esq, font=("Courier", 12), justify="center", bg="#f0f0f0")
        self.box_pilha.pack(fill="both", expand=True)

        # Log (lado direito)
        frame_dir = tk.Frame(frame3)
        frame_dir.pack(side="right", fill="both", expand=True, padx=10)
        tk.Label(frame_dir, text="Histórico:").pack()
        self.texto_log = tk.Text(frame_dir, height=10)
        self.texto_log.pack(fill="both", expand=True)

        # Botão embaixo
        frame4 = tk.Frame(self.janela, pady=20)
        frame4.pack(fill='x')
        self.botao = tk.Button(frame4, text="Próximo Passo", command=self.passo, font=("Arial", 12), bg="blue", fg="white")
        self.botao.pack()
        self.lbl_res = tk.Label(frame4, text="", font=("Arial", 16, "bold"))
        self.lbl_res.pack(pady=5)

    def escrever_log(self, texto):
        self.texto_log.insert(tk.END, texto + "\n")
        self.texto_log.see(tk.END)

    def desenhar_fita_simples(self):
        self.canvas.delete("all")
        largura = 30
        x_inicial = 20
        
        # Desenha quadradinhos
        tamanho = len(self.entrada)
        for i in range(tamanho):
            letra = self.entrada[i]
            x = x_inicial + (i * largura)
            
            cor = "#e0e0e0"
            # Se for onde o cabeçote está, pinta de amarelo
            if i == self.cabecote:
                cor = "yellow"
            
            self.canvas.create_rectangle(x, 5, x+largura, 35, fill=cor)
            self.canvas.create_text(x+(largura/2), 20, text=letra)

    def atualizar_tudo(self):
        self.lbl_estado.config(text="Estado: " + self.estado_atual)
        self.desenhar_fita_simples()

        # Limpa a lista da pilha e desenha de novo
        self.box_pilha.delete(0, tk.END)
        
        if len(self.pilha) == 0:
            self.box_pilha.insert(0, "Vazia")
        else:
            # Inverte pra mostrar o topo em cima
            copia_pilha = list(reversed(self.pilha))
            for item in copia_pilha:
                self.box_pilha.insert(tk.END, item)

    def passo(self):
        if self.aceito != None:
            return

        # Vê se a fita acabou
        tamanho_entrada = len(self.entrada)
        if self.cabecote >= tamanho_entrada:
            # Acabou a fita, verifica se o estado é final
            e_final = False
            for f in self.estados_finais:
                if self.estado_atual == f:
                    e_final = True
            
            if e_final == True:
                self.fim_jogo(True, "Aceitou! Chegou no final.")
            else:
                self.fim_jogo(False, "Rejeitou (não parou em estado final).")
            return

        letra_lida = self.entrada[self.cabecote]
        chave_busca = (self.estado_atual, letra_lida)

        self.escrever_log("Lendo " + letra_lida + " no estado " + self.estado_atual)

        # Verifica se existe regra pra isso
        if chave_busca in self.transicoes:
            regra = self.transicoes[chave_busca]
            proximo = regra['prox']
            tira = regra['pop']
            poe = regra['push']

            # 1. Tentar desempilhar (POP)
            if tira != "@":
                if len(self.pilha) == 0:
                    self.fim_jogo(False, "Erro: Tentou tirar da pilha vazia.")
                    return
                
                topo = self.pilha[-1] # pega o ultimo
                if topo != tira:
                    self.fim_jogo(False, "Erro: Topo era " + topo + " mas esperava " + tira)
                    return
                
                # Remove o ultimo
                self.pilha.pop()
                self.escrever_log(" -> Tirou " + tira)

            # 2. Empilhar (PUSH)
            if poe != "@":
                # Inverte a string pra empilhar na ordem certa
                # Ex: se for empilhar AB, o A fica no topo
                for letra in reversed(poe):
                    self.pilha.append(letra)
                self.escrever_log(" -> Colocou " + poe)

            # 3. Muda estado e anda fita
            self.estado_atual = proximo
            self.cabecote = self.cabecote + 1
            self.escrever_log(" -> Foi para " + self.estado_atual)
            
            self.atualizar_tudo()
            
        else:
            self.fim_jogo(False, "Travou: Não tem caminho definido.")

    def fim_jogo(self, ganhou, msg):
        self.aceito = ganhou
        self.botao.config(state="disabled") # desativa botao
        self.escrever_log("FIM: " + msg)
        
        if ganhou == True:
            self.lbl_res.config(text="ACEITA", fg="green")
            messagebox.showinfo("Resultado", "ACEITA!")
        else:
            self.lbl_res.config(text="REJEITADA", fg="red")
            messagebox.showerror("Resultado", "REJEITADA: " + msg)

# --- INICIALIZAÇÃO DA INTERFACE PRINCIPAL ---
root = tk.Tk()
root.title("Autômato com Pilha")
root.geometry("500x200")

alfabeto_var = tk.StringVar()
estados_var = tk.StringVar()
caminhosVet = []

frame = tk.Frame(root)
frame.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)

tk.Label(frame, text="Digite o alfabeto de entrada (ex: a,b,c)").grid(row=0, column=0, sticky="w")
tk.Entry(frame, textvariable=alfabeto_var).grid(row=0, column=1, sticky="ew")

tk.Label(frame, text="Digite o número de estados").grid(row=1, column=0, sticky="w")
tk.Entry(frame, textvariable=estados_var).grid(row=1, column=1, sticky="ew")

tk.Button(frame, text="Próximo", command=lambda: caminhos(1)).grid(
    column=1, row=2, sticky="e", padx=5, pady=10
)

root.mainloop()