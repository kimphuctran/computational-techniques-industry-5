# Computational Techniques for Smart Manufacturing in Industry 5.0: Methods and Applications

[English](README.md) · [Français](README.fr.md) · **Nederlands** · [Tiếng Việt](README.vi.md)

Redacteuren · Kim Phuc Tran · Zhenglei He  
CRC Press · 2025

[Boek bij CRC Press](https://www.routledge.com/Computational-Techniques-for-Smart-Manufacturing-in-Industry-50-Methods-and-Applications/Tran-He/p/book/9781032506203) · [Experiment starten](https://kimphuctran.github.io/computational-techniques-industry-5/?lang=nl) · [Pythonmodel](lab.py) · [Oefeningen](EXERCISES.md) · [BibTeX](book.bib)

## Hoeveel vertraging accepteer je om zware taken te spreiden?

Zes orders delen één werkstation. Elke wissel van productfamilie kost tijd. Bekijk alle 720 planningen en vergelijk de beste planning voor elk aantal opeenvolgende paren zware taken.

[![Voorbeeld van het experiment met de standaardinstellingen](preview.webp)](https://kimphuctran.github.io/computational-techniques-industry-5/?lang=nl)

Bij een boete van zes eenheden krijgt ADBECF de voorkeur. De totale termijnoverschrijding is vier tijdseenheden. Er volgen geen twee zware taken direct op elkaar.

Zoek de kleinste boete die de voorkeursvolgorde verandert. Vergelijk de eindtijd van die planning met de som van de termijnoverschrijdingen. Ze meten verschillende kosten.

## Het voorbeeld reproduceren

[Download het practicum](https://github.com/kimphuctran/computational-techniques-industry-5/archive/refs/heads/master.zip), pak het archief uit en open een terminal in de map met `lab.py`. Gebruik Python 3.10 of hoger. Het model gebruikt alleen de standaardbibliotheek.

```sh
python lab.py
python lab.py --csv results.csv
python -m unittest -v
python lab.py --help
```

Open `index.html` om offline te werken. Kies **Vergelijking vastzetten**, verplaats een schuifregelaar en vergelijk de nieuwe balken met de zwarte streepjes. Onder **Deze instellingen in Python reproduceren** vind je de opdracht voor de gekozen waarden. Het CSV-bestand bevat de onafgeronde resultaten.

Voer in de hoofdmap van de repository `python tools/build.py` uit om alle instellingen opnieuw door te rekenen en `index.html` opnieuw op te bouwen. Het script leest de [boekgegevens](book.json) en voert voor elke instelling `lab.py` uit.

## Boekgegevens

ISBN gedrukt boek 978-1-032-50620-3 · ISBN e-boek 978-1-003-39932-2 · [DOI 10.1201/9781003399322](https://doi.org/10.1201/9781003399322)

De naamsvermelding heeft betrekking op het boek. Dit zelfstandige lesvoorbeeld gebruikt gesimuleerde gegevens. Het bevat geen tekst of onderzoeksresultaten uit de hoofdstukken.

[Alle practica](https://kimphuctran.github.io/book-labs/?lang=nl) · [Boeken en conferentiebundels](https://sites.google.com/view/kim-phuc-tran#h.xxx9knt3r6xg)
