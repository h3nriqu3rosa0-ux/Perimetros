import tkinter as tk
from tkinter import ttk
from calculos_geometricos import FIGURAS, _triangulo_valido, formatar_numero, interpretar_medida


class AplicativoGeometria:
    FUNDO = "#101827"
    CARTAO = "#192538"
    TEXTO = "#F3F6FC"
    SUAVE = "#A6B4C8"
    DESTAQUE = "#54E0B5"
    ERRO = "#FF8D8D"

    def __init__(self, raiz: tk.Tk) -> None:
        self.raiz = raiz
        self.raiz.title("Geometria Viva | cálculos no seu ritmo")
        self.raiz.geometry("1050x720")
        self.raiz.minsize(900, 640)
        self.raiz.configure(bg=self.FUNDO)

        self.categoria = "Perímetro"
        self.indices = {nome: 0 for nome in FIGURAS}
        self.entradas: list[ttk.Entry] = []
        self.unidade = tk.StringVar(value="m")

        self._configurar_estilos()
        self._montar_interface()
        self._atualizar_figuras()
        self.raiz.bind_all("<Left>", self._seta_categoria)
        self.raiz.bind_all("<Right>", self._seta_categoria)
        self.raiz.bind_all("<Control-Return>", self._atalho_calcular)
        self.raiz.bind_all("<Control-l>", self._atalho_limpar)
        self.raiz.bind_all("<KeyPress>", self._atalho_categoria)

    def _configurar_estilos(self) -> None:
        estilo = ttk.Style(self.raiz)
        if "clam" in estilo.theme_names():
            estilo.theme_use("clam")
        estilo.configure("TFrame", background=self.FUNDO)
        estilo.configure("Card.TFrame", background=self.CARTAO)
        estilo.configure("TLabel", background=self.FUNDO, foreground=self.TEXTO, font=("TkDefaultFont", 11))
        estilo.configure("Muted.TLabel", background=self.FUNDO, foreground=self.SUAVE, font=("TkDefaultFont", 10))
        estilo.configure("Card.TLabel", background=self.CARTAO, foreground=self.TEXTO, font=("TkDefaultFont", 11))
        estilo.configure("Title.TLabel", background=self.FUNDO, foreground=self.TEXTO, font=("TkDefaultFont", 25, "bold"))
        estilo.configure("Subtitle.TLabel", background=self.FUNDO, foreground=self.SUAVE, font=("TkDefaultFont", 11))
        estilo.configure("Section.TLabel", background=self.CARTAO, foreground=self.TEXTO, font=("TkDefaultFont", 15, "bold"))
        estilo.configure("Result.TLabel", background=self.CARTAO, foreground=self.DESTAQUE, font=("TkDefaultFont", 23, "bold"))
        estilo.configure("TButton", font=("TkDefaultFont", 10, "bold"), padding=(12, 9))
        estilo.configure("Accent.TButton", background=self.DESTAQUE, foreground=self.FUNDO)
        estilo.map("Accent.TButton", background=[("active", "#79F0CC"), ("pressed", "#36B991")])
        estilo.configure("TEntry", fieldbackground="#0D1522", foreground=self.TEXTO, insertcolor=self.TEXTO, padding=8)
        estilo.configure("TCombobox", fieldbackground="#0D1522", foreground=self.TEXTO, padding=6)

    def _montar_interface(self) -> None:
        cabecalho = ttk.Frame(self.raiz, padding=(30, 24, 30, 12))
        cabecalho.pack(fill="x")
        ttk.Label(cabecalho, text="Geometria Viva", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            cabecalho,
            text="Perímetros, áreas e volumes sem complicação — escolha, digite e descubra.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(5, 0))

        categorias = ttk.Frame(self.raiz, padding=(30, 8, 30, 16))
        categorias.pack(fill="x")
        ttk.Label(categorias, text="O que vamos calcular?", style="Muted.TLabel").pack(side="left", padx=(0, 14))
        for indice, nome in enumerate(FIGURAS):
            botao = ttk.Button(categorias, text=f"{indice + 1}  {nome}", command=lambda n=nome: self._definir_categoria(n))
            botao.pack(side="left", padx=(0, 8))

        conteudo = ttk.Frame(self.raiz, padding=(30, 0, 30, 20))
        conteudo.pack(fill="both", expand=True)
        conteudo.columnconfigure(0, weight=1, uniform="coluna")
        conteudo.columnconfigure(1, weight=2, uniform="coluna")
        conteudo.rowconfigure(0, weight=1)

        painel_figuras = ttk.Frame(conteudo, style="Card.TFrame", padding=20)
        painel_figuras.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        ttk.Label(painel_figuras, text="Escolha a figura", style="Section.TLabel").pack(anchor="w")
        ttk.Label(
            painel_figuras,
            text="Use ↑ e ↓ para navegar; Enter abre as medidas.",
            style="Card.TLabel",
        ).pack(anchor="w", pady=(5, 14))
        lista_frame = ttk.Frame(painel_figuras, style="Card.TFrame")
        lista_frame.pack(fill="both", expand=True)
        self.lista_figuras = tk.Listbox(
            lista_frame,
            font=("TkDefaultFont", 12),
            bg="#0D1522",
            fg=self.TEXTO,
            selectbackground="#245A55",
            selectforeground=self.TEXTO,
            activestyle="none",
            highlightthickness=0,
            borderwidth=0,
            exportselection=False,
        )
        self.lista_figuras.pack(side="left", fill="both", expand=True)
        barra = ttk.Scrollbar(lista_frame, orient="vertical", command=self.lista_figuras.yview)
        barra.pack(side="right", fill="y")
        self.lista_figuras.configure(yscrollcommand=barra.set)
        self.lista_figuras.bind("<<ListboxSelect>>", self._selecionar_figura)
        self.lista_figuras.bind("<Return>", self._focar_primeira_medida)

        painel_calculo = ttk.Frame(conteudo, style="Card.TFrame", padding=24)
        painel_calculo.grid(row=0, column=1, sticky="nsew", padx=(12, 0))
        painel_calculo.columnconfigure(0, weight=1)
        self.titulo_figura = ttk.Label(painel_calculo, text="", style="Section.TLabel")
        self.titulo_figura.grid(row=0, column=0, sticky="w")
        ttk.Label(
            painel_calculo,
            text="Digite as medidas pelo teclado. Use Tab para ir ao próximo campo.",
            style="Card.TLabel",
            wraplength=500,
        ).grid(row=1, column=0, sticky="w", pady=(6, 18))

        self.formulario = ttk.Frame(painel_calculo, style="Card.TFrame")
        self.formulario.grid(row=2, column=0, sticky="ew")
        self.formulario.columnconfigure(0, weight=1)
        ttk.Label(self.formulario, text="Unidade das medidas", style="Card.TLabel").grid(
            row=20, column=0, sticky="w", pady=(12, 5)
        )
        self.seletor_unidade = ttk.Combobox(
            self.formulario,
            textvariable=self.unidade,
            values=("mm", "cm", "m", "km", "pol"),
            state="readonly",
            width=12,
        )
        self.seletor_unidade.grid(row=21, column=0, sticky="w")
        self.seletor_unidade.bind("<<ComboboxSelected>>", self._limpar_resultado)

        botoes = ttk.Frame(painel_calculo, style="Card.TFrame")
        botoes.grid(row=3, column=0, sticky="ew", pady=(20, 0))
        self.botao_calcular = ttk.Button(
            botoes, text="Calcular  ↵", style="Accent.TButton", command=self.calcular
        )
        self.botao_calcular.pack(side="left")
        ttk.Button(botoes, text="Limpar  Ctrl+L", command=self.limpar).pack(side="left", padx=(10, 0))

        self.resultado = ttk.Label(painel_calculo, text="Seu resultado aparece aqui.", style="Result.TLabel")
        self.resultado.grid(row=4, column=0, sticky="w", pady=(26, 4))
        self.status = ttk.Label(painel_calculo, text="Pronto para começar.", style="Card.TLabel", wraplength=500)
        self.status.grid(row=5, column=0, sticky="w")

        rodape = ttk.Frame(self.raiz, padding=(30, 0, 30, 18))
        rodape.pack(fill="x")
        ttk.Label(
            rodape,
            text="← → categoria   •   ↑ ↓ figura   •   Enter próximo campo   •   Ctrl+Enter calcular",
            style="Muted.TLabel",
        ).pack(anchor="w")
        self.lista_figuras.focus_set()

    def _figura_atual(self) -> Figura:
        return FIGURAS[self.categoria][self.indices[self.categoria]]

    def _atualizar_figuras(self) -> None:
        self.lista_figuras.delete(0, tk.END)
        for figura in FIGURAS[self.categoria]:
            self.lista_figuras.insert(tk.END, figura.nome)
        indice = min(self.indices[self.categoria], len(FIGURAS[self.categoria]) - 1)
        self.indices[self.categoria] = indice
        self.lista_figuras.selection_set(indice)
        self.lista_figuras.activate(indice)
        self._atualizar_formulario()

    def _atualizar_formulario(self) -> None:
        for widget in self.formulario.grid_slaves():
            if int(widget.grid_info()["row"]) < 20:
                widget.destroy()
        self.entradas.clear()
        figura = self._figura_atual()
        self.titulo_figura.configure(text=f"{figura.nome} · {self.categoria.lower()}")
        for indice, campo in enumerate(figura.campos):
            ttk.Label(self.formulario, text=campo, style="Card.TLabel").grid(
                row=indice * 2, column=0, sticky="w", pady=(0 if indice == 0 else 10, 4)
            )
            entrada = ttk.Entry(self.formulario, width=28)
            entrada.grid(row=indice * 2 + 1, column=0, sticky="ew")
            entrada.bind("<Return>", lambda evento, i=indice: self._proximo_campo(evento, i))
            entrada.bind("<KeyRelease>", self._limpar_resultado)
            self.entradas.append(entrada)
        self._mostrar_resultado("Seu resultado aparece aqui.", "")

    def _definir_categoria(self, categoria: str) -> None:
        if categoria == self.categoria:
            self.lista_figuras.focus_set()
            return
        self.categoria = categoria
        self._atualizar_figuras()
        self.lista_figuras.focus_set()

    def _selecionar_figura(self, _evento: tk.Event) -> None:
        selecao = self.lista_figuras.curselection()
        if not selecao:
            return
        self.indices[self.categoria] = selecao[0]
        self._atualizar_formulario()

    def _seta_categoria(self, evento: tk.Event) -> str | None:
        foco = self.raiz.focus_get()
        if isinstance(foco, (tk.Entry, ttk.Entry, ttk.Combobox, tk.Text)):
            return None
        nomes = list(FIGURAS)
        deslocamento = -1 if evento.keysym == "Left" else 1
        indice = (nomes.index(self.categoria) + deslocamento) % len(nomes)
        self._definir_categoria(nomes[indice])
        return "break"

    def _atalho_categoria(self, evento: tk.Event) -> str | None:
        foco = self.raiz.focus_get()
        if isinstance(foco, (tk.Entry, ttk.Entry, ttk.Combobox, tk.Text)):
            return None
        indice = {"1": 0, "2": 1, "3": 2}.get(evento.keysym)
        if indice is None:
            return None
        self._definir_categoria(list(FIGURAS)[indice])
        return "break"

    def _focar_primeira_medida(self, _evento: tk.Event) -> str:
        if self.entradas:
            self.entradas[0].focus_set()
        return "break"

    def _proximo_campo(self, _evento: tk.Event, indice: int) -> str:
        if indice + 1 < len(self.entradas):
            self.entradas[indice + 1].focus_set()
        else:
            self.calcular()
        return "break"

    def _atalho_calcular(self, _evento: tk.Event) -> str:
        self.calcular()
        return "break"

    def _atalho_limpar(self, _evento: tk.Event) -> str:
        self.limpar()
        return "break"

    def _limpar_resultado(self, _evento: tk.Event | None = None) -> None:
        self._mostrar_resultado("Seu resultado aparece aqui.", "")

    def _mostrar_resultado(self, texto: str, mensagem: str, erro: bool = False) -> None:
        self.resultado.configure(text=texto, foreground=self.ERRO if erro else self.DESTAQUE)
        self.status.configure(text=mensagem or "Pronto para começar.", foreground=self.ERRO if erro else self.TEXTO)

    def calcular(self) -> None:
        figura = self._figura_atual()
        try:
            medidas = {
                campo: interpretar_medida(entrada.get())
                for campo, entrada in zip(figura.campos, self.entradas)
            }
            if figura.nome == "Triângulo" and not _triangulo_valido(
                medidas["Lado A"], medidas["Lado B"], medidas["Lado C"]
            ):
                raise ValueError("A soma de dois lados precisa ser maior que o terceiro.")
            valor = figura.calcular(medidas)
        except ValueError as erro:
            self._mostrar_resultado("Confira as medidas", str(erro), erro=True)
            proximo = next((entrada for entrada in self.entradas if not entrada.get().strip()), None)
            if proximo is not None:
                proximo.focus_set()
            return

        expoente = {"Perímetro": "", "Área": "²", "Volume": "³"}[self.categoria]
        unidade = self.unidade.get()
        self._mostrar_resultado(
            f"{formatar_numero(valor)} {unidade}{expoente}",
            f"{self.categoria} do(a) {figura.nome.lower()} calculado com sucesso.",
        )

    def limpar(self) -> None:
        for entrada in self.entradas:
            entrada.delete(0, tk.END)
        self._mostrar_resultado("Seu resultado aparece aqui.", "Medidas limpas. Pode começar de novo.")
        if self.entradas:
            self.entradas[0].focus_set()


def iniciar() -> None:
    raiz = tk.Tk()
    AplicativoGeometria(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    iniciar()
