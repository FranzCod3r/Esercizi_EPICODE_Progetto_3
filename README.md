# Progetto 3 - Simulazione Agenzia Viaggi

## Descrizione
Questo progetto è una simulazione di un'agenzia viaggi sviluppata in Python. Utilizza le librerie NumPy per la generazione di dati casuali, Pandas per l'analisi e la manipolazione dei dati, e Matplotlib per la creazione di grafici visuali. Il codice simula la creazione di clienti, viaggi e prenotazioni, calcola statistiche sugli incassi e genera rappresentazioni grafiche dell'andamento delle vendite.

Il progetto include:
- **Classi OOP**: Definizioni per `Cliente`, `Viaggio` e `Prenotazione` con metodi per calcolare sconti e dettagli.
- **Simulazione dati**: Generazione di 100 prenotazioni casuali basate su destinazioni predefinite.
- **Analisi Pandas**: Calcolo di statistiche come incassi totali, medie per destinazione e categoria, top destinazioni e clienti.
- **Visualizzazioni Matplotlib**: Grafici a barre, linee, torta e combinati per analizzare i dati.

Il file Prenotazioni_Analizzate.csv viene generato automaticamente con i dati delle prenotazioni.

## Caratteristiche Principali
- **Gestione Prenotazioni**: Creazione dinamica di prenotazioni con sconti per clienti VIP.
- **Database Destinazioni**: Prezzi medi e categorie per varie destinazioni mondiali.
- **Statistiche Avanzate**: Incassi per categoria, durata media viaggi, top clienti e destinazioni.
- **Grafici Interattivi**: Visualizzazioni per incassi per destinazione, andamento mensile, quote di mercato e correlazioni tra incasso e durata.

Il programma:
- Genererà 100 prenotazioni casuali.
- Stamperà statistiche sulla console.
- Salverà i dati in Prenotazioni_Analizzate.csv.
- Mostrerà una serie di grafici Matplotlib (se eseguito in un ambiente con supporto grafico).

## Esempi di Output
- **Statistiche Console**: Media, minimo, massimo degli incassi, top destinazioni, ecc.
- **CSV Generato**: Tabella con colonne per Cliente, Destinazione, Categoria, Prezzo, Giorno_Partenza, Durata, Incasso.
- **Grafici**: Barre per incassi per destinazione, linea per andamento mensile, torta per quote, combinato per categoria.

## Immagini dei Grafici
Di seguito sono riportate le visualizzazioni generate dal programma:

### Incasso per Destinazione (Barre)
![Incasso per Destinazione](images/destination_revenues_barplot.png)

### Andamento Vendite Mensile (Linea)
![Andamento Vendite Mensile](images/monthly_revenue.png)

### Quote per Destinazione (Torta)
![Quote per Destinazione](images/pie_chart_destinations.png)

### Incasso Medio e Durata Media per Continente (Combinato)
![Incasso e Durata per Continente](images/revenue_by_country_and_duration.png)
