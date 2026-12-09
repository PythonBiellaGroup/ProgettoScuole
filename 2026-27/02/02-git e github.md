---
marp: true
theme: default
paginate: true
backgroundColor: #1a1a1a
backgroundImage: url('file:pbg-desktop-wallpaper.png')
backgroundSize: cover
backgroundPosition: center
color: #fff
style: |
  section {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    padding: 40px 60px 30px;
  }

  /* Il titolo sta a destra del logo PBG dello sfondo, alla sua altezza:
     il contenuto inizia sempre sotto il logo */
  h1 {
    font-size: 1.9em;
    text-align: center;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    margin: 0 0 0.35em;
    padding: 60px 0 0 240px;
  }

  /* Slide di titolo e slide "big": centrate, niente spazio per il logo */
  section.lead h1, section.big h1 {
    padding: 0;
  }

  h2 {
    font-size: 1.5em;
    text-align: center;
    margin-bottom: 0.5em;
    text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
  }

  p, li {
    font-size: 0.95em;
    line-height: 1.4;
  }

  blockquote {
    background: rgba(0,0,0,0.3);
    border-left: 5px solid #fff;
    padding: 20px;
    border-radius: 5px;
    font-style: italic;
    color: #fff;
  }

  code {
    background: rgba(0,0,0,0.5);
    padding: 2px 6px;
    border-radius: 3px;
  }

  pre {
    background: #1e1e1e;
    border-radius: 10px;
    padding: 20px;
    overflow: auto;
  }

  pre code {
    background: transparent;
    color: #d4d4d4;
    font-size: 0.85em;
    font-family: Consolas, 'Courier New', monospace;
  }

  /* Colori del codice leggibili su sfondo scuro (stile VS Code Dark) */
  pre .hljs-string { color: #ce9178; }
  pre .hljs-number { color: #b5cea8; }
  pre .hljs-keyword { color: #569cd6; }
  pre .hljs-built_in, pre .hljs-title { color: #dcdcaa; }
  pre .hljs-literal { color: #569cd6; }
  pre .hljs-comment { color: #6a9955; }

  /* Il tema default colora le righe di grigio chiaro: le togliamo */
  table tr, table tr:nth-child(2n) {
    background: transparent;
  }

  table {
    border-collapse: collapse;
    width: 100%;
    margin: 16px 0;
    background: rgba(0,0,0,0.4);
    font-size: 0.85em;
  }

  th {
    background: rgba(0,0,0,0.6);
    color: #fff;
    padding: 6px 10px;
    text-align: left;
    border: 1px solid rgba(255,255,255,0.2);
    line-height: 1.2;
    font-weight: bold;
  }

  td {
    background: rgba(0,0,0,0.55);
    color: #fff;
    padding: 6px 10px;
    border: 1px solid rgba(255,255,255,0.2);
    line-height: 1.2;
  }

  section.lead h1 {
    font-size: 2.3em;
  }

  section.big p {
    font-size: 1.4em;
    text-align: center;
  }

---

<!-- _class: lead -->

# 🕰️ Git & GitHub

## La macchina del tempo e il social network per il tuo codice

<br>

💻 **III Liceo Scientifico Biella - Scienze Applicate**
🐍 **Python Biella Group**

<!--
Nota per chi presenta: l'obiettivo di oggi NON è imparare i comandi a memoria.
È capire perché Git esiste e perché tutti i programmatori lo usano.
I comandi arrivano solo alla fine, e solo come "assaggio".
-->

---

# ✋ Alzi la mano chi...

- ha mai salvato un file come `compito_finale_v2_VERO.docx`
- ha mai perso un lavoro perché il PC si è spento o la chiavetta si è rotta
- ha mai fatto un lavoro di gruppo dove **nessuno sapeva qual era l'ultima versione**
- ha mai rovinato qualcosa che funzionava, per una "piccola modifica"

<br>

---

# 📁 Il problema del "filename hell"

```
indovina.py
indovina_v2.py
indovina_v2_funzionante.py
indovina_v2_funzionante_VERO.py
indovina_v2_funzionante_VERO_definitivo.py
```

**Domanda esistenziale:** quale delle sei consegno? 🤔

*Spoiler: finirete per consegnare quella sbagliata.*

---

# 🎯 Cosa vorremmo poter fare?

**Vorrei...**

- 🔍 capire **quali modifiche** sono state fatte al codice
- 👤 sapere **chi** le ha fatte e **quando**
- 📚 avere lo **storico** di tutte le versioni
- ⏪ **ripartire dall'ultimo punto che so essere corretto**, se qualcosa si rompe
- 👥 lavorare in più persone **senza sovrascrivere** il lavoro degli altri

<br>

*Esiste già qualcosa del genere? Sì, e lo conoscete meglio di quanto pensiate...* 👇

<!--
Passaggio chiave: prima il bisogno, poi gli esempi (videogiochi, Google Docs), poi la soluzione (Git).
-->

---

# 🎮 In realtà lo sapete già!

Prima del boss finale di un videogioco, che cosa fate?

**Salvate la partita.** 💾

- Se il boss vi distrugge, **ricaricate il salvataggio**
- Potete avere **tanti salvataggi** in momenti diversi
- Ognuno ha associato un momento preciso del gioco

<br>

**Git = i salvataggi dei videogiochi, ma per il vostro codice.**

---

# 📝 E un altro esempio che usate tutti i giorni

**La "cronologia versioni" di Google Docs**
*(o di Word/PowerPoint)*

- Vedi **chi** ha scritto cosa
- Vedi **quando**
- Puoi **tornare indietro** a ieri, alla settimana scorsa, a un mese fa

<br>

**Git è la stessa idea, ma per il codice. E molto più potente.** 🚀

---

# 🧰 Cos'è Git?

Un **programma gratuito** che installi sul tuo computer e che:

- 📚 **ricorda** ogni versione del tuo progetto
- ⏪ ti fa **tornare indietro** quando rompi qualcosa
- 🔀 ti fa **provare idee folli** senza rovinare il lavoro buono
- 👥 ti fa **lavorare in gruppo** senza pestarvi i piedi

<br>

*Creato nel 2005 da Linus Torvalds, lo stesso di Linux.*

---

<!-- _class: big -->

# 📸 La metafora che vi serve

Git è una **macchina fotografica per il vostro progetto**.

Ogni volta che scattate, Git fotografa **tutti i file** in quel momento
e ci attacca una **didascalia**.

L'album di tutte le foto è la **storia** del vostro progetto.
E potete **tornare a qualsiasi foto**, quando volete.

---

# 🏠 Parola nuova: **repository**

Il **repository** (o **repo**) è:

> la cartella del tuo progetto **+** il suo album di foto nascosto

- È una normale cartella con i tuoi file
- Dentro c'è una cartella nascosta (`.git`) che è **la memoria di Git**
- Un progetto = un repository

<br>

🧳 *Pensatelo come uno zaino che si ricorda tutto quello che ci avete messo dentro, e quando.*

---

# 📸 Parola nuova: **commit**

Un **commit** = **una foto** del progetto in quel momento, con una **didascalia**.

La didascalia si chiama *commit message*.

| ❌ Didascalie inutili | ✅ Didascalie utili |
|---|---|
| "fix" | "Risolto bug: il gioco non finiva mai" |
| "roba" | "Aggiunto contatore dei tentativi" |
| "asdfghjkl" | "Spostato il controllo della vittoria in una funzione" |
| "funziona non toccare" | "Aggiunta modalità difficile con 1 solo tentativo" |

*Scrivete per il vostro "io" del futuro, che tra un mese non si ricorderà niente.*

---

# 🙋 Parola nuova: **add**

Prima di una foto di gruppo, ognuno **si mette in posa**.
Con Git è uguale: **voi scegliete chi entra nella foto.**

```
git add indovina.py
git commit -m "Aggiunto limite di tentativi"
```

Perché due passaggi? Perché magari avete modificato 5 file,
ma volete fotografare **solo i 2** che parlano della stessa cosa.

*Foto ordinate = storia leggibile.*

---

# 🌌 Parola nuova: **branch** (ramo)

**Vuoi provare a cambiare il finale della storia, senza rovinare l'originale?**

Crei un **universo parallelo**: un *branch*.

```
principale:  ●─●─●─────────●    ← funzionante
                 \       /
nuova-idea:       ●─●─●─●       ← esperimenti
```

- Nel ramo puoi **sperimentare senza paura**
- Se l'esperimento va male: **butti il ramo**, il principale è intatto
- Se va bene: **lo unisci** al principale (si chiama *merge*)

<!--
Analogia alternativa per chi non gioca ai videogiochi: il ramo è la "brutta copia",
il merge è ricopiare in "bella copia" solo quello che è venuto bene.
-->

---

# 👥 Il lavoro di gruppo, con Git

Immaginate tre studenti, che lavorano allo stesso programma:

- Uno lavora sui messaggi del gioco → **ramo `messaggi`**
- Uno lavora sulla difficoltà → **ramo `difficolta`**
- Uno lavora sugli aiuti al giocatore → **ramo `aiuti`**

Ognuno lavora **nel proprio universo**. 🌍🌎🌏
Quando hanno finito, **Git unisce i tre universi** in uno solo.

**Nessuno sovrascrive nessuno.** Niente più *"ma io l'avevo già fatto!"*

---

# 🎓 Ricapitoliamo Git

| Nella vita reale | In Git si chiama |
|---|---|
| Cartella del progetto con memoria | **repository** |
| Mettersi in posa per la foto | **add** |
| Foto + didascalia | **commit** |
| L'album di tutte le foto | **storia** (*log*) |
| Universo parallelo / brutta copia | **branch** |
| Unire gli universi | **merge** |

---

# 🤔 Git e GitHub sono la stessa cosa?

# **NO!** 🙅

<br>

**Git** sta a **GitHub** come la **macchina fotografica** sta a **Instagram**.

📸 → 📱

La fotocamera scatta le foto.
Instagram le **mostra al mondo** e permette di **seguire, commentare, collaborare**.

---

# ⚖️ Git vs GitHub

| | 📸 **Git** | 📱 **GitHub** |
|---|---|---|
| **Cos'è** | Un programma | Un sito web |
| **Dove vive** | Sul tuo computer | Su internet |
| **Serve internet?** | No | Sì |
| **A cosa serve** | Tenere la storia del progetto | Condividere, collaborare, mostrare |
| **Analogia** | Fotocamera | Instagram |

<br>

*GitHub non è l'unico "Instagram del codice": esistono GitLab e Bitbucket. Ma GitHub è il più usato.*
*Nato nel 2008, dal 2018 è di proprietà di Microsoft.*

---

# 🦸 I 4 punti di forza di GitHub

1. ☁️ **Backup**: il tuo codice è al sicuro
2. 🤝 **Collaborazione**: lavorare insieme senza litigare
3. 🌍 **Vetrina**: il tuo profilo è il tuo curriculum
4. 📚 **Biblioteca**: milioni di progetti da cui imparare

---

# ☁️ Il backup

Il tuo laptop cade in un lago durante la gita? 🏞️💦
Il cane mangia la chiavetta USB? 🐶

**Il codice è su GitHub. Tu stai bene.**

```
💻 il tuo PC ──── git push ───▶ ☁️ GitHub        (pubblica le tue foto nuove)
💻 il tuo PC ◀─── git pull ──── ☁️ GitHub        (scarica le foto degli altri)
💻 nuovo PC  ◀─── git clone ─── ☁️ GitHub        (scarica tutto l'album, la prima volta)
```

*È come caricare le foto su Instagram, ma con la storia completa di ogni modifica.*

---

# 🤝 Collaborare

Su GitHub un progetto può avere **migliaia di persone**. Come si evita il caos?

### 🙋 **Pull request** = "Prof, guardi cosa ho fatto: la unisce?"

1. Lavori nel tuo ramo
2. Chiedi: *"Posso unire il mio lavoro al progetto?"*
3. Gli altri **leggono, commentano, suggeriscono**
4. Se va bene: **merge** ✅

*È come il "Suggerisci modifiche" di Google Docs, ma per il codice.*

---

# 🍴 Fork: unire le idee

Trovi un progetto bellissimo di qualcun altro. Vuoi cambiarlo a modo tuo?

**Fork** = ti fai una **fotocopia tutta tua** del progetto.

- Puoi modificarla quanto vuoi
- L'originale **non cambia**
- Se la tua versione è fantastica, puoi proporla all'autore (con una pull request) 🏆

---

# 📱 Sì, GitHub ha i pulsanti da social network

| Pulsante | Cosa fa | Sui social si chiama... |
|---|---|---|
| ⭐ **Star** | Salva e premia un progetto | Like / Salva |
| 🍴 **Fork** | Ne fai una copia tua | Remix |
| 👀 **Watch** | Ricevi le notifiche | Attiva la campanella |
| 👥 **Follow** | Segui una persona | Follower |
| 🐛 **Issues** | Segnali un problema o proponi un'idea | Segnala / Commenta |

---

# 🌍 La vetrina

Il tuo profilo GitHub è **l'Instagram del programmatore**:

- 🟩 Ogni giorno in cui lavori, un **quadratino diventa verde**
- 📂 Mostri i tuoi progetti
- 📄 Un recruiter o un'università può **vedere cosa sai fare davvero**

> Dire "so programmare" è facile.
> Far vedere 30 progetti su GitHub è un'altra storia.

---

# 📚 La biblioteca

**Gran parte del software del mondo è pubblico su GitHub**
*(si chiama **open source**)*:

- 🐍 **Python stesso** vive su GitHub
- 🎮 Tanti strumenti e videogiochi
- 🚀 Il codice NASA: il framework di volo F´, usato anche dall'elicottero **Ingenuity su Marte**
- 🤖 Moltissimi progetti di **intelligenza artificiale**

Potete **leggerlo, copiarlo (rispettando la licenza), imparare da come l'hanno scritto.**

*È come poter entrare nella cucina di un ristorante stellato e leggere la ricetta.* 👨‍🍳

---

# 🧊 Curiosità: il caveau dei ghiacci

Nel 2020 GitHub ha archiviato **una copia di milioni di repository pubblici**
in un **caveau sotto i ghiacci delle isole Svalbard**, in Norvegia.

Obiettivo: **conservare il codice per le generazioni future.**

<br>

---

# 🔒 Attenzione: Git ricorda TUTTO

La memoria di Git è la sua forza. Ma anche il suo pericolo:

- ❌ Mai caricare **password**, chiavi segrete, dati personali
- ❌ Anche se **cancelli** il file dopo, **resta nella storia**
- ✅ Esiste il file `.gitignore`: la lista delle cose **da non fotografare**

*È come la foto imbarazzante della festa: una volta pubblicata, anche se la cancelli qualcuno l'ha già salvata.* 📸😬

**Repository pubblico = vetrina. Repository privato = diario segreto.**

---

# 🎬 Demo dal vivo

---

# 🚀 SFIDA PER IL PROSSIMO INCONTRO

1. ✅ Creare un account GitHub
2. Creare il repository `indovina-il-numero` (o col nome di un vostro progetto)
3. Caricare il codice (trovate `indovina.py` nel materiale del gioco)
4. Scrivere un **README** decente
5. Fare **almeno 3 commit** con messaggi sensati
6. Inviare il link al prof

**Bonus:** Trovate un progetto che vi piace su GitHub e mettete una ⭐

---

# 🎓 Recap: da portare a casa

- 📸 **Git** = fotocamera: scatta le "foto" (commit) del tuo progetto
- 🌌 **Branch** = universi paralleli per sperimentare senza paura
- 📱 **GitHub** = Instagram del codice: backup, collaborazione, vetrina
- 🍴 **Fork + Pull request** = copiare, migliorare, proporre
- 🔒 **Mai password** nei repository

<br>

> *Imparate Git e non perderete mai più un progetto.*

---
<style scoped>
img {
  display: block;
  margin: 0 auto;
}
</style>

## Grazie per l'attenzione...

<br>

![width:300px](./pbg-qr-code.png)

> *Diventerete talmente bravi che vorrete versionare anche i compiti di letteratura!*

> *"C'è sempre qualcosa da imparare per migliorarci e crescere…**insieme!**"*
