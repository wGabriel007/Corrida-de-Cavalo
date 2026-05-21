import tkinter as tk
import random
import time
import threading

# ─── Configurações ───────────────────────────────────────────
TAMANHO_PISTA = 600
LARGURA_JANELA = 800
ALTURA_JANELA = 500
VELOCIDADE_MS = 100  # milissegundos entre cada rodada

CAVALOS = [
    {"nome": "Trovão",    "cor": "#e74c3c", "posicao": 0, "chegou": False},
    {"nome": "Relâmpago", "cor": "#3498db", "posicao": 0, "chegou": False},
    {"nome": "Vendaval",  "cor": "#2ecc71", "posicao": 0, "chegou": False},
    {"nome": "Furacão",   "cor": "#f39c12", "posicao": 0, "chegou": False},
]

MARGEM_ESQUERDA = 120
LARGURA_CAVALO  = 40
ALTURA_CAVALO   = 25
ESPACO_LINHA    = 80
Y_INICIAL       = 80

# ─── Aplicação principal ──────────────────────────────────────
class CorridaDeCavalo:
    def __init__(self, root):
        self.root = root
        self.root.title("🏇 Corrida de Cavalos")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a1a2e")

        self.aposta = tk.StringVar(value="")
        self.corrida_ativa = False
        self.vencedor = None

        self._construir_ui()

    # ── Interface ──────────────────────────────────────────────
    def _construir_ui(self):
        # Título
        tk.Label(
            self.root, text="🏁  CORRIDA DE CAVALOS  🏁",
            font=("Arial", 18, "bold"), bg="#1a1a2e", fg="#f1c40f"
        ).pack(pady=(15, 5))

        # Canvas da pista
        self.canvas = tk.Canvas(
            self.root, width=LARGURA_JANELA - 20, height=380,
            bg="#27ae60", highlightthickness=0
        )
        self.canvas.pack(padx=10, pady=5)
        self._desenhar_pista_inicial()

        # Painel inferior
        painel = tk.Frame(self.root, bg="#1a1a2e")
        painel.pack(fill="x", padx=10, pady=5)

        # Aposta
        tk.Label(
            painel, text="Aposte em:", font=("Arial", 11, "bold"),
            bg="#1a1a2e", fg="white"
        ).pack(side="left", padx=(10, 5))

        for cavalo in CAVALOS:
            rb = tk.Radiobutton(
                painel, text=cavalo["nome"],
                variable=self.aposta, value=cavalo["nome"],
                font=("Arial", 10, "bold"),
                bg="#1a1a2e", fg=cavalo["cor"],
                selectcolor="#0f3460",
                activebackground="#1a1a2e", activeforeground=cavalo["cor"]
            )
            rb.pack(side="left", padx=5)

        # Botões
        self.btn_iniciar = tk.Button(
            painel, text="▶  INICIAR",
            font=("Arial", 11, "bold"), bg="#e74c3c", fg="white",
            relief="flat", padx=12, pady=4,
            command=self._iniciar_corrida
        )
        self.btn_iniciar.pack(side="right", padx=(5, 10))

        self.btn_reiniciar = tk.Button(
            painel, text="🔄  REINICIAR",
            font=("Arial", 11, "bold"), bg="#2980b9", fg="white",
            relief="flat", padx=12, pady=4,
            command=self._reiniciar
        )
        self.btn_reiniciar.pack(side="right", padx=5)

        # Status
        self.label_status = tk.Label(
            self.root, text="Escolha um cavalo e clique em INICIAR!",
            font=("Arial", 11), bg="#1a1a2e", fg="#ecf0f1"
        )
        self.label_status.pack(pady=(0, 10))

    # ── Pista ──────────────────────────────────────────────────
    def _desenhar_pista_inicial(self):
        self.canvas.delete("all")
        self.retangulos = []
        self.labels_canvas = []

        # Linha de chegada
        x_chegada = MARGEM_ESQUERDA + TAMANHO_PISTA
        self.canvas.create_line(
            x_chegada, 10, x_chegada, 370,
            fill="#f1c40f", width=3, dash=(8, 4)
        )
        self.canvas.create_text(
            x_chegada, 15, text="🏁 META",
            fill="#f1c40f", font=("Arial", 9, "bold"), anchor="n"
        )

        for i, cavalo in enumerate(CAVALOS):
            y = Y_INICIAL + i * ESPACO_LINHA

            # Raia
            self.canvas.create_rectangle(
                MARGEM_ESQUERDA, y - 20,
                MARGEM_ESQUERDA + TAMANHO_PISTA, y + 20,
                fill="#229954", outline="#1a7a40", width=1
            )

            # Nome do cavalo
            self.canvas.create_text(
                5, y, text=cavalo["nome"],
                fill=cavalo["cor"], font=("Arial", 9, "bold"), anchor="w"
            )

            # Cavalo (retângulo colorido)
            rect = self.canvas.create_rectangle(
                MARGEM_ESQUERDA + cavalo["posicao"],
                y - ALTURA_CAVALO // 2,
                MARGEM_ESQUERDA + cavalo["posicao"] + LARGURA_CAVALO,
                y + ALTURA_CAVALO // 2,
                fill=cavalo["cor"], outline="white", width=2
            )
            # Emoji no cavalo
            lbl = self.canvas.create_text(
                MARGEM_ESQUERDA + cavalo["posicao"] + LARGURA_CAVALO // 2,
                y, text="🐴", font=("Arial", 14)
            )
            self.retangulos.append(rect)
            self.labels_canvas.append(lbl)

    # ── Atualizar canvas ───────────────────────────────────────
    def _atualizar_canvas(self):
        for i, cavalo in enumerate(CAVALOS):
            y = Y_INICIAL + i * ESPACO_LINHA
            x1 = MARGEM_ESQUERDA + cavalo["posicao"]
            x2 = x1 + LARGURA_CAVALO
            self.canvas.coords(self.retangulos[i], x1, y - ALTURA_CAVALO // 2, x2, y + ALTURA_CAVALO // 2)
            self.canvas.coords(self.labels_canvas[i], x1 + LARGURA_CAVALO // 2, y)

    # ── Corrida ────────────────────────────────────────────────
    def _iniciar_corrida(self):
        if not self.aposta.get():
            self.label_status.config(text="⚠️  Escolha um cavalo para apostar!", fg="#e74c3c")
            return
        if self.corrida_ativa:
            return

        self.corrida_ativa = True
        self.vencedor = None
        self.btn_iniciar.config(state="disabled")
        self.label_status.config(text="🏇  Corrida em andamento...", fg="#f1c40f")

        thread = threading.Thread(target=self._loop_corrida, daemon=True)
        thread.start()

    def _loop_corrida(self):
        while self.vencedor is None:
            for cavalo in CAVALOS:
                if not cavalo["chegou"]:
                    cavalo["posicao"] += random.randint(5, 20)
                    if cavalo["posicao"] >= TAMANHO_PISTA:
                        cavalo["posicao"] = TAMANHO_PISTA
                        cavalo["chegou"] = True
                        if self.vencedor is None:
                            self.vencedor = cavalo
            self.root.after(0, self._atualizar_canvas)
            time.sleep(VELOCIDADE_MS / 1000)

        self.root.after(0, self._fim_corrida)

    # ── Fim ────────────────────────────────────────────────────
    def _fim_corrida(self):
        self.corrida_ativa = False
        aposta = self.aposta.get()

        if self.vencedor["nome"] == aposta:
            msg = f"🎉  {self.vencedor['nome']} VENCEU! Você GANHOU a aposta!"
            cor = "#2ecc71"
        else:
            msg = f"🏆  {self.vencedor['nome']} VENCEU! Você perdeu a aposta 😢"
            cor = "#e74c3c"

        self.label_status.config(text=msg, fg=cor)

    # ── Reiniciar ──────────────────────────────────────────────
    def _reiniciar(self):
        if self.corrida_ativa:
            return
        for cavalo in CAVALOS:
            cavalo["posicao"] = 0
            cavalo["chegou"] = False
        self.vencedor = None
        self.aposta.set("")
        self.btn_iniciar.config(state="normal")
        self.label_status.config(
            text="Escolha um cavalo e clique em INICIAR!", fg="#ecf0f1"
        )
        self._desenhar_pista_inicial()


# ─── Main ─────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = CorridaDeCavalo(root)
    root.mainloop()
