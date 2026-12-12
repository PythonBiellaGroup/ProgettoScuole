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

# Le origini di Python

<div class="question">Secondo voi, come è nato un linguaggio di programmazione come Python, famoso in tutto il mondo?</div>

---

<!-- _class: lead -->

# Le origini di Python

<div class="question">Secondo voi, come è nato un linguaggio di programmazione come Python, famoso in tutto il mondo?</div>

<br>
<div class="choice">A — Da un gruppo di informatici nei laboratori di IBM</div>
<div class="choice">B — Da un informatico europeo a casa sua, annoiato durante le vacanze natalizie</div>
<div class="choice">C — Da una coppia di ingegneri in un garage della Silicon Valley</div>


---

<!-- _class: lead -->

# Il nome

<div class="question">Perché si chiama Python?</div>


---

<!-- _class: lead -->

# 📜 Una storia breve

- **1989**: Guido van Rossum ci lavora come side-project durante le vacanze natalizie
- **1991**: prima versione pubblica
- Voleva costruire un linguaggio potente, ma più semplice e rapido da scrivere rispetto a quelli dell'epoca. L'idea era rendere la programmazione più semplice e accessibile
- Il nome viene dai **Monty Python**, gruppo comico inglese
- Voleva un nome corto e fuori dagli schemi. È un indizio dello spirito di Python: programmare può essere una cosa seria, ma non deve essere noiosa.
- Oggi siamo alla versione **Python 3.15**: il ciclo di sviluppo continua


<blockquote>Esempio di come una singola persona può impattare (positivamente) in modo globale.</blockquote>

---

<!-- _class: lead -->

# import this 

<div class="question">import antigravity</div>

---

# 🧘 Lo Zen di Python

```python
import this
```

Principi che ritrovi nel codice:

- **Esplicito** è meglio che implicito
- **Semplice** è meglio che complesso
- La **Leggibilità** è importante
- Evitare ambiguità

<blockquote>Sono principi di buon senso applicati all'Informatica</blockquote>


---

# ⚡ Semplice meglio che complesso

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

# ✍️ Esplicito meglio che implicito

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

# 🕵️ Attenzione: si può essere criptici anche in Python...

```python
def f(x, y):
    z = x * y * 0.22
    return z

i = f(150, 5)
```

**Lo zen di Python è una raccomandazione per chi sviluppa**

Non è garantita dal linguaggio!

---

<!-- _class: lead -->

# Dove si usa Python?

<div class="question">È solo un linguaggio per imparare o ci si fanno cose serie?</div>

---

# 🐍 Le ragioni del successo di Python

- 🔓 open source
- 🧱 ad alto livello
- ⚙️ interpretato
- 💻 portabile
- 🧭 multi-paradigma
- 🌐 supportato da un ecosistema enorme


---

# 🔋 “Batteries included”

<br>

Prima le librerie standard:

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

Usato ovunque non significa “da usare sempre”.

---

# 🎯 Quiz: trova l'intruso

Quale affermazione è meno corretta?

<div class="choice">A — Python privilegia leggibilità</div>
<div class="choice">B — Python ha un ecosistema enorme</div>
<div class="choice">C — Python è sempre il più veloce</div>
<div class="choice">D — Python è adatto alla prototipazione</div>

---

<!-- _class: lead -->

# La conoscenza

<div class="question">Se aveste la ricetta segreta per la torta più buona del mondo, la terreste chiusa in cassaforte o la pubblichereste online?</div>


---

<!-- _class: compact -->

# 🔓 L'Open Source

Nel software esiste anche una filosofia diversa: l'**Open Source**. Il codice sorgente è reso disponibile con una licenza che permette di usarlo, studiarlo, modificarlo e ridistribuirlo secondo le sue condizioni.

Python è cresciuto anche e soprattutto grazie a persone e organizzazioni che possono imparare dal codice, riutilizzarlo e proporre miglioramenti.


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

# Chi ci guadagna?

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
