
*D4 exp farm bot challenge*

This challenge consists of creating an on-screen automation for Diablo 4 gameplay.

The automation was tested with characters from all classes, prioritizing area damage skills.

Key shortcuts were used: 1 for basic attacks, 2 for Core attacks, and 3 and 4 for user-selected attacks.

The challenge requires:

“”"# Autonomous Combat and Exploration Bot — Diablo IV

Create a farming bot in **Python** (PyAutoGUI + PyTesseract) that runs in a **continuous loop**, prioritizing the character's **survival** and **autonomy**.

> **Disclaimer**: strictly for educational use. Automation may violate the game's terms of service. You are responsible for assessing risks and impacts.

---

## Objective

Implement a bot capable of:
- **Reading HP via OCR** and **healing** immediately when health drops to **≤ 50%**.
- **Engage in combat** whenever a target is detected.
- **Explore the map** autonomously when there is no target.
- **Recover after death** (revive, wait for loading, and heal).

---

## Requirements

- Python **3.8+**
- Libraries:
  - `pyautogui`
  - `pytesseract`
  - `Pillow`
  - (Optional) `opencv-python` for more robust template matching
- **Tesseract OCR** installed on the system and configured in the `PATH` (or pointed to via environment variable).

```bash
Run the command pip install -r requirements.txt in the root of the bot_diablo folder, or the command pip install pyautogui pytesseract pillow opencv-python

On Windows, install Tesseract (e.g., from the UB Mannheim project) and ensure something like C:\\Program Files\\Tesseract-OCR is in the PATH.


Quick execution

Adjust the reference images (e.g., IMG_ARROW, IMG_LIFE, IMG_REVIVE) in the images/ folder.

Configure the config.ini file (example below).

Open the game in window/borderless mode at the resolution you will be using.

Run the main script by going to the folder where the bot folder is located.

Run python -m bot_diablo.main or python main.py

## Usage:

Open the Diablo 4 game and start gameplay.

Open the character menu and add the basic attack to shortcut 1, another attack to shortcut 2, and so on up to shortcut 4. (Prioritize area attacks.)

Take your character to a large area with enemies and run the automation.

Note that the character will attack at intervals according to the sequence entered in the “do_combat” function.
Note that the character will constantly walk around and search for enemies. If the player's character falls, the automation will click the button to revive the character.

##Limitations:
As this is only a bot for farming, actions such as picking or scenario interactions are not included.

If you want to change something or add something to this bot, please create a fork and make those changes.
```

***Portuguese***
*Desafio D4 exp farm bot*

Esse desafio consiste na criação de uma automação em tela para gameplay de Diablo 4.

Os testes dessa automação foram feitos com personagens de todas as classes, de maneira a qual se priorizou skills de dano em area.

Foram utilizados os atalhos de tecla 1 para golpe basico,  2 para golpes de Core 3 e 4 para golpes da escolha do usuario.

O desafio exige :

"""# Bot Autônomo de Combate e Exploração — Diablo IV

Crie um bot de farm em **Python** (PyAutoGUI + PyTesseract) que roda em **loop contínuo**, priorizando **sobrevivência** e **autonomia** do personagem.

> **Disclaimer**: uso estritamente educacional. Automação pode violar termos de serviço do jogo. Você é responsável por avaliar riscos e impactos.

---

## Objetivo

Implementar um bot capaz de:
- **Ler HP por OCR** e **curar** imediatamente quando a vida cair para **≤ 50%**.
- **Engajar combate** sempre que um alvo for detectado.
- **Explorar o mapa** de forma autônoma quando não houver alvo.
- **Recuperar pós-morte** (reviver, aguardar carregamento e curar).

---

## Requisitos

- Python **3.8+**
- Bibliotecas:
  - `pyautogui`
  - `pytesseract`
  - `Pillow`
  - (Opcional) `opencv-python` para *template matching* mais robusto
- **Tesseract OCR** instalado no sistema e configurado no `PATH` (ou apontado via variável de ambiente).

```bash
Execute o comando pip install -r requiriments.txt na raiz da pasta bot_diablo, ou o comando pip install pyautogui pytesseract pillow opencv-python

No Windows, instale o Tesseract (por exemplo, do projeto UB Mannheim) e garanta algo como C:\\Program Files\\Tesseract-OCR no PATH.


Execução rápida

Ajuste as imagens de referência (ex.: IMG_ARROW, IMG_LIFE, IMG_REVIVE) na pasta images/.

Configure o arquivo config.ini (exemplo abaixo).

Abra o jogo em modo janela/borderless na resolução que você vai usar.

Rode o script principal indo ate a pasta onde é localizado a pasta do bot

Execute python -m bot_diablo.main ou python main.py

## Utilização:

Abra o jogo Diablo 4 e inicie a gameplay

Aba o menu do personagem e adicione o golpe basico no atalho 1 , outro ataque no atalho 2 e assim por diante até o atalho 4. (Priorize ataques em area)

Leve seu personagem a uma area ampla com inimigos e rode a automação.

Observe que o personagem ira atacar por intervalos de acordo com a sequencia inscrita na função " do_combat ".
Observe que o personagem irá andar e buscar inimigos constantemente, caso o personagem do jogador caia, a automação irá clicar no botam para reviver o personagem.

##Limitações:
Como se trata apenas de um bot para farm, não está incluso açoes como picking ou interações de cenário.

Caso queiram alterar algo, ou adicionar algo a esse bot, peço para que crie um fork e faça essas modificações.

