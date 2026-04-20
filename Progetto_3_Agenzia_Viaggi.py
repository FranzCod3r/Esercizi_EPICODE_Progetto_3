#Progetto - simulazione di una Agenzia viaggi

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# Configurazione generale
# ---------------------------
SEED = 42
np.random.seed(SEED)

# database prezzi medi per destizaione
DB_PREZZI_DESTINAZIONI = {
    "Roma":       {"categoria": "Europa",  "prezzo_medio": 350.0},
    "Parigi":     {"categoria": "Europa",  "prezzo_medio": 420.0},
    "Londra":     {"categoria": "Europa",  "prezzo_medio": 450.0},
    "Berlino":    {"categoria": "Europa",  "prezzo_medio": 380.0},
    "Madrid":     {"categoria": "Europa",  "prezzo_medio": 360.0},
    "Amsterdam":  {"categoria": "Europa",  "prezzo_medio": 480.0},
    "Praga":      {"categoria": "Europa",  "prezzo_medio": 300.0},
    "Vienna":     {"categoria": "Europa",  "prezzo_medio": 390.0},

    "Tokyo":      {"categoria": "Asia",  "prezzo_medio": 1500.0},
    "Bangkok":    {"categoria": "Asia",  "prezzo_medio": 900.0},
    "Singapore":  {"categoria": "Asia",  "prezzo_medio": 1300.0},
    "Seoul":      {"categoria": "Asia",  "prezzo_medio": 1250.0},

    "Dubai":      {"categoria": "Medio Oriente","prezzo_medio": 1100.0},

    "New York":   {"categoria": "America",  "prezzo_medio": 1200.0},
    "Los Angeles":{"categoria": "America",  "prezzo_medio": 1300.0},
    "Miami":      {"categoria": "America",  "prezzo_medio": 1150.0},
    "Toronto":    {"categoria": "America",  "prezzo_medio": 1000.0},

    "Marrakech":  {"categoria": "Africa",   "prezzo_medio": 500.0},
    "Il Cairo":   {"categoria": "Africa",   "prezzo_medio": 450.0},

    "Sydney":     {"categoria": "Oceania",  "prezzo_medio": 1600.0},
    "Melbourne":  {"categoria": "Oceania",  "prezzo_medio": 1550.0}
}

#lista contenente i nomi destinazioni in database
DESTINAZIONI = list(DB_PREZZI_DESTINAZIONI.keys())


# -----------------------------------------------
# Fase 1: Creazione Classi Cliente, Viaggio, Prenotazione
# -----------------------------------------------

class Cliente:

    def __init__(self, nome: str, eta: int, vip: bool = False):
        self.nome = nome
        self.eta = eta
        self.vip = vip
        
    def info(self):
        stato = "VIP" if self.vip else "Standard"
        return f"Nome: {self.nome} | Età: {self.eta} | Stato: {stato}"

    def __repr__(self):
        return f"Cliente(nome={self.nome}, eta={self.eta}, vip={self.vip})"


class Viaggio:

    def __init__(self, destinazione: str, prezzo: float, durata_giorni: int, ):
        self.destinazione = destinazione
        self.prezzo = prezzo
        self.durata_giorni = durata_giorni

    def info(self):
        return f"Destinazione: {self.destinazione} | Prezzo: {self.prezzo}€ | Durata: {self.durata_giorni}gg"

    def __repr__(self):
        return f"Viaggio(destinazione={self.destinazione}, prezzo={self.prezzo}, durata={self.durata_giorni})"


class Prenotazione:
    """
     Classe Prenotazione che collega un Cliente a un Viaggio.
    -Calcola importo finale: sconto 10% se cliente.vip == True
    -Metodo dettagli() che restituisce le informazioni complete della prenotazione
    """

    def __init__(self, cliente: Cliente, viaggio: Viaggio):
        self.cliente = cliente
        self.viaggio = viaggio
        self.importo_finale = self.calcola_importo()

    def calcola_importo(self) -> float:
        prezzo = self.viaggio.prezzo
        if self.cliente.vip:       # controlla se vip == True
            prezzo = prezzo * 0.9  # sconto 10%
        return round(prezzo, 2)

    def dettagli(self):
        vip_status = "VIP✅" if self.cliente.vip else "Standard"
        return (
            f"Cliente: {self.cliente.nome} ({vip_status}) | "
            f"Destinazione: {self.viaggio.destinazione} | "
            f"Durata: {self.viaggio.durata_giorni}gg | "
            f"Importo: {self.importo_finale}€"
        )

    def __repr__(self):
        return f"Prenotazione(cliente={self.cliente.nome}, viaggio={self.viaggio.destinazione}, importo={self.importo_finale})"

# ---------------------------
# Fase 2: Simulazione array NumPy
# ---------------------------

# Genero 100 prezzi tra 200 e 2000 euro
prezzi = np.random.uniform(200, 2000, 100)

def simula_prenotazioni(prezzi):
    """ Calcola statistiche di array 'prezzi' delle prenotazioni"""

    # Statistiche base
    media = np.mean(prezzi)
    minimum = np.min(prezzi)
    maximum = np.max(prezzi)
    std = np.std(prezzi)

    # Percentuale sopra la media, filtra i prezzi maggiori di 'media' (True/False)
    # divide per il totale defgli elementi in 'prezzi' e moltiplica *100 (ottenere %)
    percent_sopra_media = np.sum(prezzi > media) / len(prezzi) * 100

    # Stampa con f-string
    print(f"Media: {media:.2f} €")
    print(f"Minimo: {minimum:.2f} €")
    print(f"Massimo: {maximum:.2f} €")
    print(f"Deviazione standard: {std:.2f}")
    print(f"Percentuale sopra la media: {percent_sopra_media:.2f}%")

# -------------------------------------------
# Fase 3: DataFrame Pandas e generazione dati
# -------------------------------------------

#Creazione dataframe - intestazione colonne
DATA = {"Cliente":[],
        "Destinazione":[],
        "Categoria":[],
        "Prezzo":[],
        "Giorno_Partenza":[],
        "Durata":[],
        "Incasso":[]
        }

df = pd.DataFrame(DATA)

# Creo un date-range mensile da sfruttare per le analisi
date_range = pd.date_range("2025-01-01", periods=12, freq="ME")

#Funzione per popolare il DataFrame
def aggiungi_prenotazione(df, pren: Prenotazione):
    '''Aggiunge tutti i dati da class "Prenotazione()" al dataframe "df",
    "categoria" viene prese direttamente da "destinazione" in DB_PREZZI_DESTINAZIONI'''
    destinazione = pren.viaggio.destinazione
    categoria = DB_PREZZI_DESTINAZIONI[destinazione]["categoria"]

    df.loc[len(df)] = {
        "Cliente": pren.cliente.nome,
        "Destinazione": destinazione,
        "Categoria": categoria,
        "Prezzo": pren.viaggio.prezzo,
        "Giorno_Partenza": np.random.choice(date_range),
        "Durata": pren.viaggio.durata_giorni,
        "Incasso": pren.importo_finale
    }

#----Analisi Avanzata Pandas----#

def analisi_avanzata_incassi(df: pd.DataFrame):
    #Incasso Totale Agenzia
    incasso_agency = df["Incasso"].sum()
    #incasso medio per Destinazione:
    incasso_medio_destinazione = df.groupby("Destinazione")["Incasso"].mean()
    #Top 3 DESTINAZIONI più vendute
    top3_vendute = df["Destinazione"].value_counts().head(3)
    top3_incasso = df.groupby("Destinazione")["Incasso"].sum().sort_values(ascending=False).head(3)
    #Incasso totale per categoria:
    incasso_categoria = df.groupby("Categoria")["Incasso"].sum()
    #Durata media dei Viaggi (giorni):
    durata_media_categoria = df.groupby("Categoria")["Durata"].mean().round().astype(int)
    #Stampa analisi to CSV:
    df.to_csv("Prenotazioni_Analizzate.csv", encoding="utf-8-sig")
           
    print("\n-------Statistiche Incassi Totali------\n")
    print(f"Numero prenotazioni generate: {len(df)}")
    print(f"Incasso totale agenzia: €{incasso_agency:.2f}\n")
    print("Incasso medio per destinazione in €:")
    print(incasso_medio_destinazione, "\n")
    print("Top 3 DESTINAZIONI per numero di prenotazioni:")
    print(top3_vendute, "\n")
    print("Top 3 DESTINAZIONI per incasso totale in €:")
    print(top3_incasso, "\n")
    
    print("\n-------Analisi Avanzata Pandas------\n")
    print("Incasso Totale per Categoria in €:")
    print(incasso_categoria, "\n")
    print("Durata media Viaggi - in giorni:")
    print(durata_media_categoria, "\n")

#Estensioni
def get_top_clienti(df: pd.DataFrame, N: int = 3):
    """
    Restituisce i N clienti con il maggior numero di prenotazioni.
    """
    top_clienti = df["Cliente"].value_counts().head(N)
    print(f"\n--- Top {N} Clienti per Numero di Prenotazioni ---\n")
    print(top_clienti)
    return top_clienti

# ---------------------------
# Fase 4: Grafici Matplotlib
# ---------------------------

def plot_incasso_per_destinazione(df: pd.DataFrame):
    '''plot di un dataframe che raggruppa le DESTINAZIONI per incassi totali'''
    incasso_dest = df.groupby("Destinazione")["Incasso"].sum()
    importo = 1500 #filtro per incasso minimo da mostrare
    filtrato = incasso_dest[incasso_dest >= importo].sort_values() #filtro per mostrare solo destinazioni con incasso >= importo €
    n=len(filtrato)
    colors =  plt.cm.summer_r(np.linspace(0, 1, n)) #colormap per colorare le barre in modo graduale
    plt.figure(figsize=(12,4), dpi=150)

    plt.bar(filtrato.index,   # asse x - index = nomi "Destinazione"
            filtrato.values,  # asse y - valori incasso
            color=colors,
            edgecolor="black",
            width=0.4, #larghezza barre
            alpha=0.7  #trasparenza
    )

    plt.title("Incasso per Destinazione", fontsize=14)
    plt.xlabel("Destinazione")
    plt.xticks(fontsize=7)
    plt.ylabel("Incassi €")
    plt.tight_layout()
    plt.show()
    plt.close()

def plot_incassi_menisli(df: pd.DataFrame):
    '''plot che mostra l'andamento mensile delle vendite'''
    #converte la colonna "Giorno_Partenza" in formato datetime
    df["Giorno_Partenza"] = pd.to_datetime(df["Giorno_Partenza"])
    df_monthly = (
        df.resample("M", on="Giorno_Partenza")["Incasso"]
          .sum()
          .sort_index()
    )

    plt.figure(figsize=(6,4), dpi=150)

    plt.plot(
        df_monthly.index,  # asse x - index giorni
        df_monthly.values, # asse y - incassi
        color="green",
        marker="o",
        linestyle="-",
        label="Vendite"
    )
    
    plt.title("Andamento Vendite", fontsize=14)
    plt.xlabel("Giorni")
    plt.ylabel("Incassi €")
    plt.tight_layout()
    plt.show()
    plt.close()

def plot_percentuale_vendite():
    '''Mostra grafico a torta con % quote di incassi raggruppate per destinazione'''
    incasso_dest = df.groupby("Destinazione")["Incasso"].sum()
    
    #Filtro per migliorare la visualizzazione del grafico
    percentuali = incasso_dest / incasso_dest.sum() * 100
    soglia = 5 #mostra sopra '5' %
    #Divido in destinazioni principali e minori->(sotto < soglia)
    dest_maggiori = incasso_dest[percentuali >= soglia]
    dest_minori = incasso_dest[percentuali < soglia].sum()
    # Raggruppo le destinazioni minori in unica fetta chiamata "Other Destinations"
    if dest_minori > 0:
        dest_maggiori["Other destinations"] = dest_minori
    
    plt.figure(figsize=(8,6), dpi=120)
    plt.pie(
        dest_maggiori.values,   # percentuali vendite
        labels=dest_maggiori.index, # nomi destinazioni
        autopct="%1.1f%%",      # formato percentuali
        startangle=90,          
        colors=["gold", "lightgreen", "skyblue", "salmon"],
        wedgeprops={"edgecolor": "black"}, # bordo segmenti
        shadow=True
    )

    plt.title("Quote per Destinazione", fontsize=14)
    plt.tight_layout()
    plt.show()
    plt.close()

def plot_incasso_durata_categoria(df: pd.DataFrame):
    """
    Grafico combinato:
    - Barre: incasso medio per continente
    - Linea: durata media viaggio per continente
    """
    incasso_medio = df.groupby("Categoria")["Incasso"].mean()
    durata_media = df.groupby("Categoria")["Durata"].mean()

    categorie = incasso_medio.index
    
    colors =  plt.cm.summer_r(np.linspace(0, 1, len(incasso_medio))) #colormap per colorare le barre in modo graduale
    fig, ax1 = plt.subplots(figsize=(10, 5), dpi=130)

    # --- Barre: incasso medio ---
    ax1.bar(
        categorie,
        incasso_medio.values,
        color=colors,
        alpha=0.7,
        label="Incasso medio (€)"
    )
    ax1.set_ylabel("Incasso medio (€)", color="steelblue")
    ax1.tick_params(axis="y", labelcolor="steelblue")

    # --- Linea: durata media ---
    ax2 = ax1.twinx()
    ax2.plot(
        categorie,
        durata_media.values,
        color="red",
        marker="o",
        linewidth=2,
        label="Durata media (giorni)"
    )
    ax2.set_ylabel("Durata media (giorni)", color="darkred")
    ax2.tick_params(axis="y", labelcolor="darkred")

    plt.title("Incasso Medio e Durata Media per Continente", fontsize=14)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    plt.close()

def mostra_grafici():
    '''raggruppa le funzioni plot per mostrare tutti i grafici'''
    plot_incasso_per_destinazione(df)
    plot_incassi_menisli(df)
    plot_percentuale_vendite()
    plot_incasso_durata_categoria(df)

# =========================================
# ESECUZIONE DEMO
# =========================================

def main():

    # -----------------------------------------
    # Dimostrazione class Prenotazione()
    # -----------------------------------------

    print("\n--- DEMO PRENOTAZIONE ---")

    demo_cliente = Cliente("Luigi", 40, vip=True)
    demo_viaggio = Viaggio("Tokyo", DB_PREZZI_DESTINAZIONI["Tokyo"]["prezzo_medio"], 10)
    demo_pren = Prenotazione(demo_cliente, demo_viaggio)

    print("Importo calcolato:", demo_pren.calcola_importo())
    print("Dettagli prenotazione:", demo_pren.dettagli(), "\n")

    # -----------------------------------------
    # Simulazione prenotazioni e popolamento DataFrame
    # -----------------------------------------
    # Genera clienti di esempio
    clienti = [
        Cliente("Marco", 34, vip=True),
        Cliente("Anna", 28, vip=False),
        Cliente("Luca", 45, vip=False),
        Cliente("Giulia", 31, vip=True),
        Cliente("Paolo", 52, vip=False)
    ]

    # Creo 100 prenotazioni casuali e popolo il DataFrame
    n_prenotazioni = 100 
    #LOGICA riempimento random di df=pd.DataFrame(DATA):
    for _ in range(n_prenotazioni):
        cliente = np.random.choice(clienti)
        destinazione = np.random.choice(DESTINAZIONI)
        prezzo_base = DB_PREZZI_DESTINAZIONI[destinazione]["prezzo_medio"]
        durata = np.random.randint(3, 15)  # durata casuale 3-14 giorni

        viaggio = Viaggio(destinazione, prezzo_base, durata)
        prenotato = Prenotazione(cliente, viaggio)
        #popolo il Dataframe tramite funzione:
        aggiungi_prenotazione(df, prenotato)


    # Stampa Statistiche Pandas
    analisi_avanzata_incassi(df)

    # Mostra Top Clienti con più prenotazioni
    get_top_clienti(df, 3)

    # Mostra Grafici
    mostra_grafici()

if __name__ == "__main__":
    main()