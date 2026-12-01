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
## Prendi, modifica, condividi

III Liceo Scientifico — Scienze Applicate

Python Biella Group · 2026-27

---

<!-- _class: lead -->

<div class="question">Cosa, se condivisa, si moltiplica invece di diminuire?</div>

<div class="choice">A — Denaro</div>
<div class="choice">B — Conoscenza</div>
<div class="choice">C — Punti vita</div>

**30 secondi. Poi dite il perché.**

---

<!-- _class: lead -->

# 🧠 Conoscenza condivisa

<div class="big">Si moltiplica</div>

È il principio alla base dell'Open Source:

una soluzione può essere studiata, migliorata e riutilizzata da tante persone.

---

# 🔓 Che cos'è l'Open Source?

**Codice sorgente accessibile e modificabile**

- trasparenza
- collaborazione
- revisione tra persone
- miglioramenti condivisi
- licenze che definiscono cosa si può fare

<blockquote>Open non significa “senza regole”. Significa “con una licenza pubblica”.</blockquote>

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

# 🌍 Dove lo incontri ogni giorno

- **Linux / Android**: server, telefoni, dispositivi
- **Firefox**: browser
- **LibreOffice**: scrittura e fogli
- **VLC**: video
- **Python**: dati, automazione, AI
- **Blender**: grafica 3D
- **Godot**: videogiochi

<blockquote>L'Open Source è una parte dell'infrastruttura digitale, non una nicchia.</blockquote>

---

# 🐍 Python: perché è interessante?

- open source
- ad alto livello
- interpretato
- portabile
- multi-paradigma
- supportato da un ecosistema enorme

<blockquote>Python cerca di rendere il codice leggibile prima che “furbo”.</blockquote>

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

# 🧭 Due stili di python

<br>

**Script**

```python
nome = input("Come ti chiami? ")
print("Ciao", nome)
```

**OOP**

```python
class Giocatore:
    def __init__(self, nome):
        self.nome = nome
```

Uno è adatto a sequenze brevi. L'altro organizza sistemi più grandi.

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

# 🎯 Sfida lampo

<div class="question">Migliorate il nome di questa funzione:</div>

```python
def f(a, b):
    return (a + b) / 2
```

Avete 30 secondi.



---

# 📜 Una storia breve

- **1989**: Guido van Rossum inizia il progetto durante le vacanze
- **1991**: prima versione pubblica
- Il nome viene dai **Monty Python**
- Oggi: Python 3 è la linea principale
- **Python 3.14** è la versione stabile recente; il ciclo di sviluppo continua

<blockquote>Da progetto di una persona a ecosistema globale.</blockquote>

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

Usato ovunque non significhi “perfetto ovunque”.

---

# 🤖 Python nell'era dell'AI

<br>

L'AI può:

- spiegare un errore
- cercare alternative
- tradurre o riassumere documentazione
- proporre test

Ma non può verificare da sola requisiti, correttezza, sicurezza,  comportamenti.

<blockquote>Tu sei responsabile del risultato, anche quando l'hai chiesto all'AI.</blockquote>

---

# 💪 Come si impara davvero?

<div class="big">Facendo + sbagliando</div>

1. prova a leggere il problema
2. scrivi una prima soluzione
3. esegui il codice
4. leggi l'errore
5. modifica una cosa alla volta
6. verifica anche casi limite

<blockquote>Copiare una soluzione raddoppia la fretta. Capirla raddoppia l'apprendimento.</blockquote>

---

# 🐛 Debug = investigazione

| Sintomo | Domanda |
|---|---|
| errore di sintassi | dove manca un simbolo? |
| `NameError` | la variabile esiste? |
| `TypeError` | gli oggetti hanno i tipi giusti? |
| risultato sbagliato | quale ipotesi è falsa? |

Lo stacktrace non è un giudizio, è un indizio!

---

# 🎯 Quiz: trova l'intruso

Quale affermazione è meno corretta?

<div class="choice">A — Python privilegia leggibilità</div>
<div class="choice">B — Python ha un ecosistema enorme</div>
<div class="choice">C — Python è sempre il più veloce</div>
<div class="choice">D — Python è adatto alla prototipazione</div>

**20 secondi.**

---

# 🚀 Ricapitolando

- Open Source = codice disponibile con una licenza
- Python privilegia leggibilità e rapidità di sviluppo
- libreria standard ed ecosistema esterno sono i suoi superpoteri
- il codice si legge più spesso di quanto si scriva
- gli errori sono dati utili
- l'AI è un alleato: tu resti responsabile

---

# 🏁 Un pensiero per casa

<div class="question">Quale progetto potresti creare e poi condividere?</div>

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
