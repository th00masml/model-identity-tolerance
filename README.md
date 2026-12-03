# Tożsamość modelu jako relacja tolerancji

Projekt pracy teoretycznej (logika, filozofia języka) o tym, kiedy dwa artefakty modelu językowego są "tym samym modelem".

## Teza robocza

"Behawioralnie nieodróżnialny w granicach ε" jest relacją zwrotną i symetryczną, ale nie przechodnią. Łańcuch kwantyzacji FP16 ≈ Q8 ≈ Q6 ≈ Q5 ≈ Q4 ≈ Q3 ≈ Q2 ma strukturę sorytu: każdy krok jest nieodróżnialny, końce nie są. Stąd twierdzenia o "tym samym modelu" w kartach modeli, benchmarkach i podpisach wag są często źle określone.

Praca ma dać formalną ramę (kandydaci: przestrzenie tolerancji, superwaluacje, przybliżona bisymulacja), wyprowadzić z niej, które twierdzenia o tożsamości są dobrze określone, i zakończyć kryterium sprawdzalnym na opublikowanych danych o kwantyzacji.

## Materiał empiryczny do wykorzystania

Zebrany w repozytorium th00masml/NLTK, branch `th00masml/cool-edison-ipfnpt` (raporty i notatki z grudnia 2026):

- Etykieta "Q4_K_M" nie wyznacza pliku: Liu i Tsai, arXiv 2610.19498.
- Ten sam poziom kwantyzacji, różne zachowanie zależnie od źródła builda: Patodiya, arXiv 2609.05881 v3; Singh i in., arXiv 2610.04403, sek. 4.9.
- Karty modeli różnych dostawców podają sprzeczne wyniki dla tego samego modelu.
- Backend i wersja runtime'u zmieniają zachowanie przy tych samych wagach: arXiv 2605.19537, 2608.04714.

## Stan sprawdzenia nowości (3 grudnia 2026)

Werdykt: częściowo uprzedzone. Żadne znalezione źródło nie stwierdza, że ε-nieodróżnialność artefaktów modelu jest relacją tolerancji ani że drabina kwantyzacji jest sorytem. Większość elementów otoczenia już istnieje. Szczegóły i log wyszukiwań: `notes/neighbour_fulltext.md`, `notes/philosophy_prior_art.md`.

Prace, wobec których trzeba się ustawić:

- Ferrario: arXiv 2607.00220 (przeczytane w całości), FAccT 2025 (arXiv 2506.03233), arXiv 2605.23922 o EU AI Act. Tożsamość jako relacja równoważności przez stypulowaną funkcję poziomów; autor sam opisuje koszt ("flicker in and out of existence").
- Hasan, arXiv 2605.30448: definicja (ε, q, t, A)-nieodróżnialności, bez badania własności relacji.
- Jones, Ladyman, Nefdt, "Counting (on) large language models", PhilSci-Archive 27985.
- Rababah i in., arXiv 2607.08734 i TopoQuant 2611.00631: dane Q8 do Q2, każdy poziom porównany tylko z bazą.
- Xiang i Shao, arXiv 2202.01214: przybliżona bisymulacja dla skompresowanych sieci.

Zagrożenia:

1. Matematyka jest elementarna (nierówność trójkąta). Wkładem muszą być konsekwencje i kryterium.
2. Przesłanka sorytu może być fałszywa na danych: krok baza do Q8_0 bywa już duży (Llama-3.2-3B, ARC 0,741 do 0,628), a poniżej 4 bitów jest urwisko. Łańcuch jest sorytem tylko dla niektórych metryk i ε.
3. Kontrstanowiska: Halpern 2008, "Intransitivity and Vagueness"; Dzhafarov i Dzhafarov 2010.
4. Kryterium może nie być sprawdzalne na opublikowanych danych, bo nikt nie porównuje sąsiednich poziomów ze sobą.

Sformułowanie, które zostaje: twierdzenie "ten sam model" o zbiorze artefaktów jest dobrze określone przy ε dokładnie wtedy, gdy zbiór ma średnicę co najwyżej ε; każde inne rozstrzygnięcie wymaga niekanonicznej stypulacji punktu odniesienia albo podziału.

Niesprawdzone: Google Scholar, DBLP, ACM DL, OpenReview; arXiv 2608.11225; teksty OpenSSF, NIST, ISO; literatura o regresji modeli (Bansal, Yan, Milani Fard). Część klasycznych cytowań (Luce 1956, Zeeman 1962, Goodman 1951 i inne) podana z pamięci.

## Następne kroki

1. Przeczytać Halperna 2008 i arXiv 2608.11225.
2. Policzyć odległości między sąsiednimi poziomami kwantyzacji na małym modelu, żeby sprawdzić, czy przesłanka sorytu w ogóle zachodzi.
3. Wybrać formalizm i naszkicować definicje.
