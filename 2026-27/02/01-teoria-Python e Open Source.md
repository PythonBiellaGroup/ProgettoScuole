---
marp: true
theme: default
paginate: true
backgroundColor: #111827
backgroundImage: url('file:pbg-desktop-wallpaper.png')
backgroundSize: cover
backgroundPosition: center
color: #fff
style: |
  section {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    padding: 54px 64px;
    background-color: #111827;
    background-image: url('file:pbg-desktop-wallpaper.png');
    background-size: cover;
    background-position: center;
    color: #ffffff;
  }
  h1 {
    font-size: 2.15em;
    text-align: center;
  }
  h2 {
    font-size: 1.5em;
  }
  p, li {
    font-size: 1.02em;
    line-height: 1.42;
  }
  blockquote {
    background: rgba(17,24,39,0.78);
    border-left: 6px solid #60a5fa;
    border-radius: 8px;
    padding: 14px 18px;
    color: #ffffff;
  }
  code {
    background: rgba(0,0,0,0.72);
    color: #fef08a;
    padding: 2px 6px;
    border-radius: 5px;
    font-family: Consolas, 'Courier New', monospace;
  }
  pre {
    background: rgba(15,23,42,0.94);
    border: 2px solid rgba(96,165,250,0.35);
    border-radius: 12px;
    padding: 16px 20px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.35);
  }
  pre code {
    background: transparent;
    color: #d4d4d4;
    font-size: 1.08em;
    line-height: 1.28;
    padding: 0;
  }
  pre code .hljs-comment,
  pre code .hljs-quote {
    color: #a8b2c1;
    font-style: italic;
  }
  pre code .hljs-string {
    color: #f1fa8c;
  }
  pre code .hljs-keyword,
  pre code .hljs-selector-tag {
    color: #8be9fd;
  }
  pre code .hljs-function .hljs-title,
  pre code .hljs-title.function_,
  pre code .hljs-built_in {
    color: #50fa7b;
  }
  pre code .hljs-variable,
  pre code .hljs-params,
  pre code .hljs-property {
    color: #ffb86c;
  }
  pre code .hljs-number,
  pre code .hljs-literal {
    color: #bd93f9;
  }
  pre code .hljs-symbol,
  pre code .hljs-operator {
    color: #ff79c6;
  }
  table {
    width: 100%;
    table-layout: fixed;
    background: #1e293b;
    color: #ffffff;
    font-size: 1.12em;
    line-height: 1.25;
  }
  th, td {
    border: 1px solid rgba(255,255,255,0.18);
    color: #ffffff;
    padding: 12px 14px;
    vertical-align: middle;
  }
  th {
    background: #2563eb;
    color: #ffffff;
  }
  td {
    background: #1e293b;
  }
  .question {
    text-align: center;
    font-size: 1.55em;
    line-height: 1.25;
  }
  .choice {
    background: rgba(255,255,255,0.10);
    border-radius: 12px;
    padding: 12px 16px;
    margin: 7px 0;
  }
  .big {
    text-align: center;
    font-size: 2.3em;
    font-weight: 800;
  }
  .visual-strip {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin: 22px 0;
  }
  .visual-item {
    flex: 1;
    padding: 12px 8px;
    border: 1px solid rgba(96,165,250,0.45);
    border-radius: 12px;
    background: rgba(255,255,255,0.10);
    text-align: center;
  }
  .visual-icon {
    display: block;
    margin-bottom: 4px;
    font-size: 1.65em;
  }
  section.compact {
    padding: 44px 54px;
  }
  section.compact p,
  section.compact li {
    font-size: 0.94em;
  }
  section.compact pre code {
    font-size: 1em;
  }
  section.compact table {
    font-size: 1em;
  }
  @media print {
    section {
      background-color: #111827;
    }
  }
---

<!-- _class: lead -->

# 🐍 Python + Open Source
## Siamo sulle spalle dei giganti

III Liceo Scientifico — Scienze Applicate

Python Biella Group · 2026-27

---

<!-- _class: lead -->

# Domanda 1 — Le origini

<div class="question">Secondo voi, come è nato un linguaggio di programmazione come Python, famoso in tutto il mondo?</div>

**Fate qualche ipotesi...**

---

<!-- _class: compact -->

# Risposta — Le origini

Python è nato come progetto personale di **Guido van Rossum**, programmatore olandese, durante le vacanze di Natale del **1989**.

Aveva qualche giorno libero e voleva costruire un linguaggio potente, ma più semplice e rapido da scrivere rispetto a quelli dell'epoca. L'idea era rendere la programmazione più semplice e accessibile.

---

<!-- _class: lead -->

# Domanda 2 — 📜 Il nome

<div class="question">Perché si chiama Python?</div>

---

<!-- _class: compact -->

# Risposta — Il nome

Il serpente non c'entra: Guido van Rossum scelse il nome dai copioni del *Monty Python's Flying Circus*,  un gruppo comico inglese, che stava leggendo in quel periodo.

Voleva un nome corto e fuori dagli schemi. È un indizio dello spirito di Python: programmare può essere una cosa seria, ma non deve essere noiosa.

---

<!-- _class: lead -->

# 📜 Una storia breve

- **1989**: Guido van Rossum inizia il progetto durante le vacanze
- **1991**: prima versione pubblica
- Il nome viene dai **Monty Python**
- Oggi: Python 3 è la linea di versione principale
- **Python 3.15** è la versione stabile recente; il ciclo di sviluppo continua

<blockquote>Da progetto di una persona a ecosistema globale.</blockquote>

---

<!-- _class: lead -->

# Domanda 3 — Cosa distingue il codice Python?

<div class="question">Avete mai visto il codice di un videogioco o di un sito web? Che impressione vi fa a prima vista?</div>



---

<!-- _class: compact -->

# Risposta — La leggibilità

Python dà importanza alla leggibilità: il codice si legge molto più spesso di quanto si scriva. Guardiamo gli esempi nelle prossime slide e poi proviamo dal vivo:

```python
nomi = ["Ada", "Guido", "Grace"]
for nome in nomi:
    print(f"Ciao, {nome}!")
```

Non servono mille simboli per esprimere un'idea. Se qualcosa non funziona, l'errore è un indizio da leggere e verificare, non un giudizio.

---

# 🧘 Lo Zen di Python

```python
import this
```

Principi che ritrovi nel codice:

- **Esplicito** è meglio che implicito
- **Semplice** è meglio che complesso
- **Leggibile** conta
- Evitare ambiguità

<blockquote>Queste idee sono tecniche. E anche umane.</blockquote>


---

# ⚡ Prima differenza

<br>

**Python**

```python
print("Hello World!")
```

**C**

```c
#include <stdio.h>
int main(void) {
    printf("Hello World!\n");
    return 0;
}
```

Python astrae parte della complessità della macchina, ma non è sempre il linguaggio più veloce.

---

# 🕵️ Esplicito o criptico?

```python
def f(x, y):
    z = x * y * 0.22
    return z

iva = f(150, 5)
```

**Cosa rappresentano `f`, `x`, `y` e `0.22`?**

La risposta dovrebbe essere evidente dal codice.

---

# ✍️ Rendi il codice leggibile

```python
def calcola_iva(prezzo, quantita):
    aliquota_iva = 0.22
    totale_netto = prezzo * quantita
    return totale_netto * aliquota_iva

iva_da_pagare = calcola_iva(150, 5)
```

- nomi nel linguaggio del problema
- formule facili da verificare
- comportamento prevedibile

---

<!-- _class: lead -->

# Domanda 4 — Dove si usa Python?

<div class="question">È solo un linguaggio per imparare o ci si fanno cose serie?</div>

---

<!-- _class: compact -->

# Risposta — Python nella realtà

Python è tra i linguaggi più usati al mondo. Viene usato anche in alcune parti di piattaforme come **YouTube, Spotify e Instagram**.

Si usa per analizzare dati scientifici, automatizzare attività, controllare dispositivi, creare giochi e sviluppare strumenti di intelligenza artificiale.

Con gli stessi mattoncini si può realizzare un piccolo gioco in pochi minuti oppure contribuire a un progetto reale.

<div class="visual-strip">
  <div class="visual-item"><span class="visual-icon">📊</span><strong>Dati</strong></div>
  <div class="visual-item"><span class="visual-icon">⚙️</span><strong>Automazione</strong></div>
  <div class="visual-item"><span class="visual-icon">🎮</span><strong>Giochi</strong></div>
  <div class="visual-item"><span class="visual-icon">🤖</span><strong>AI</strong></div>
</div>

---

# 🐍 Python: perché è interessante?

- 🔓 open source
- 🧱 ad alto livello
- ⚙️ interpretato
- 💻 portabile
- 🧭 multi-paradigma
- 🌐 supportato da un ecosistema enorme


---

# 🔋 “Batteries included”

<br>

Prima libreria standard:

- file e cartelle / date e orari
- rete e email / matematica
- database / compressione
- test

```python
from pathlib import Path

file = Path("dati.csv")
```

---

# 🔌 Poi arriva l'ecosistema

| Serve per… | Librerie |
|---|---|
| dati | pandas, polars |
| numeri | numpy |
| grafici | matplotlib, plotly |
| giochi | pygame, pygame-zero |
| web | django, flask, fastapi |
| AI | pytorch, scikit-learn |

<blockquote>Non devi sapere tutto. Devi capire cosa cercare e come controllarlo.</blockquote>

---

# 🏭 Python nel mondo reale

- **CERN**: analisi e automazione
- **NASA**: strumentazione e analisi
- **Web**: API e backend
- **Data science**: analisi, grafici, modelli
- **AI**: prototipi e ricerca
- **Finanza**: risk analysis e automazione
- **Didattica**: prototipi rapidi

Usato ovunque non significa “perfetto ovunque”.

---

<!-- _class: lead -->

# Domanda 5 — La conoscenza

<div class="question">Se aveste la ricetta segreta per la torta più buona del mondo, la terreste chiusa in cassaforte o la pubblichereste online?</div>


---

<!-- _class: compact -->

# Risposta — 🔓 L'Open Source

Nel software esiste anche una filosofia diversa: l'**Open Source**. Il codice sorgente è reso disponibile con una licenza che permette di usarlo, studiarlo, modificarlo e ridistribuirlo secondo le sue condizioni.

Python è cresciuto anche grazie a persone e organizzazioni che possono imparare dal codice, riutilizzarlo e proporre miglioramenti.


---

# 🧩 Quattro libertà

| Libertà | Esempio |
|---|---|
| Usare | eseguire il programma |
| Studiare | capire il funzionamento |
| Modificare | adattarlo alle proprie esigenze |
| Ridistribuire | condividere copie o miglioramenti |

Licenze diverse possono imporre obblighi o limitazioni.

---

<!-- _class: lead -->

# Domanda 6 — Chi ci guadagna?

<div class="question">Se è aperto e spesso gratuito, perché tante persone dedicano tempo a scrivere codice per gli altri?</div>

---

<!-- _class: compact -->

# Risposta — Collaborare per...

1. **Non reinventare la ruota:** riusi strumenti già creati invece di partire ogni volta da zero.
2. **Trovare più errori:** più persone possono esaminare il codice e proporre soluzioni.
3. **Imparare e farsi conoscere:** contribuisci, impari dagli altri e mostri le tue capacità.

Anche aziende e professionisti possono trarne vantaggio: condividere strumenti fa crescere un ecosistema da cui tutti possono ricavare valore.

<div class="visual-strip">
  <div class="visual-item"><span class="visual-icon">♻️</span><strong>Riusa</strong></div>
  <div class="visual-item"><span class="visual-icon">🔎</span><strong>Controlla</strong></div>
  <div class="visual-item"><span class="visual-icon">🌱</span><strong>Impara</strong></div>
</div>

---

# 🌍 L'open source ogni giorno

- **Linux / Android**: server, telefoni, dispositivi
- **Firefox**: browser
- **LibreOffice**: scrittura e fogli
- **VLC**: video
- **Python**: dati, automazione, AI
- **Blender**: grafica 3D
- **Godot**: videogiochi

<blockquote>L'Open Source è una parte dell'infrastruttura digitale, non una nicchia.</blockquote>

---

# 🎯 Quiz finale: trova l'intruso

Quale affermazione è meno corretta?

<div class="choice">A — Python privilegia leggibilità</div>
<div class="choice">B — Python ha un ecosistema enorme</div>
<div class="choice">C — Python è sempre il più veloce</div>
<div class="choice">D — Python è adatto alla prototipazione</div>

---

# 🚀 Ricapitolando

- Open Source = codice disponibile con una licenza
- Python privilegia leggibilità e rapidità di sviluppo
- Libreria standard ed ecosistema esterno sono i suoi superpoteri
- il codice si legge più spesso di quanto si scriva

---

# 🏁 Un pensiero per casa

<div class="question">Quale progetto ti piacerebbe creare e poi condividere?</div>

- un gioco
- un quiz
- un bot
- una dashboard
- un'utility scolastica
- una soluzione per il territorio

<blockquote>Il primo progetto non deve essere perfetto. Deve essere leggibile, testabile e migliorabile.</blockquote>

---

<style scoped>
img {
  display: block;
  margin: 0 auto;
}
</style>

# Grazie!

![width:280px](./pbg-qr-code.png)

> “C'è sempre qualcosa da imparare per migliorarci e crescere… **insieme!**”
