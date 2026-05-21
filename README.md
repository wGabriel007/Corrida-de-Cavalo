# 🏇 Corrida de Cavalos

Um jogo de corrida de cavalos com **interface gráfica** feito em Python usando a biblioteca **Tkinter**.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Interface-Tkinter-green)
![Status](https://img.shields.io/badge/Status-Concluído-brightgreen)

---

## 🎮 Sobre o Projeto

Este projeto simula uma corrida de cavalos onde o jogador pode **apostar** em um dos 4 cavalos e assistir à corrida em tempo real por uma interface gráfica animada.

---

## 🖥️ Visual do Jogo

```
🏁  CORRIDA DE CAVALOS  🏁
═══════════════════════════════════════════════════
   Trovão:  [🐴------------------------------------] 
 Relâmpago: [------🐎------------------------------]
  Vendaval: [----------🏇--------------------------]
   Furacão: [----------------🦄--------------------]
═══════════════════════════════════════════════════
```

---

## ✨ Funcionalidades

- 🐴 **4 cavalos** com nomes e cores únicos
- 🎰 **Sistema de apostas** — escolha seu favorito antes da corrida
- 🏇 **Animação em tempo real** — cavalos se movem no canvas
- 🏁 **Linha de chegada** tracejada em amarelo
- 🏆 **Resultado** — mensagem ao final informando se ganhou ou perdeu
- 🔄 **Botão reiniciar** — jogue quantas vezes quiser

---

## 🐴 Os Cavalos

| # | Nome | Cor |
|---|------|-----|
| 1 | Trovão | 🔴 Vermelho |
| 2 | Relâmpago | 🔵 Azul |
| 3 | Vendaval | 🟢 Verde |
| 4 | Furacão | 🟠 Laranja |

---

## 🚀 Como Executar

### Pré-requisitos
- [Python 3.x](https://www.python.org/downloads/) instalado
- Marcar **"Add Python to PATH"** durante a instalação

### Passos

1. **Clone o repositório:**
```bash
git clone https://github.com/wGabriel007/Corrida-de-Cavalo.git
```

2. **Entre na pasta do projeto:**
```bash
cd Corrida-de-Cavalo
```

3. **Execute o jogo:**
```bash
python Corrida_de_Cavalo.py
```

> ✅ O Tkinter já vem incluído com o Python, não é necessário instalar nenhuma dependência extra!

---

## 🗂️ Estrutura do Projeto

```
Corrida-de-Cavalo/
│
├── Corrida_de_Cavalo.py      # Código principal do jogo
├── EXPLICACAO_DO_CODIGO.txt  # Explicação detalhada do código
└── README.md                 # Este arquivo
```

---

## 🛠️ Tecnologias Utilizadas

| Biblioteca | Uso |
|---|---|
| `tkinter` | Interface gráfica |
| `random` | Movimentos aleatórios dos cavalos |
| `threading` | Animação sem travar a janela |
| `time` | Controle de velocidade da corrida |

---

## 📖 Como Jogar

1. Execute o programa
2. **Escolha um cavalo** clicando no botão de rádio correspondente
3. Clique em **▶ INICIAR** para começar a corrida
4. Torça pelo seu cavalo! 🤞
5. Ao final, veja se você **ganhou** 🎉 ou **perdeu** 😢
6. Clique em **🔄 REINICIAR** para jogar novamente

---

## 👨‍💻 Autor

Feito por **Gabriel Silva**  
🔗 [github.com/wGabriel007](https://github.com/wGabriel007)

---

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar e modificar!
