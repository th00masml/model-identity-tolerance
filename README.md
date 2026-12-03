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

## Stan sprawdzenia nowości

Jedno wyszukiwanie w jednym indeksie (alphaXiv, 3 grudnia 2026). Nie znaleziono pracy o nieprzechodniości ani sorycie w kontekście kwantyzacji. To słaby dowód.

Do przeczytania w całości przed dalszą pracą:

- "A Category Theory Account of AI Identity", arXiv 2607.00220 (najbliższy sąsiad; znany tylko abstrakt).
- "Bounded Behavioral Indistinguishability for Black-Box LLM Distillation", arXiv 2605.30448.
- "Behavioral Capacity Certificates for Quantized Language Models", arXiv 2609.37887.
- "TopoQuant", arXiv 2611.00631.

Nieprzeszukane: PhilPapers, Synthese, Minds and Machines, Journal of Philosophical Logic.

## Następne kroki

1. Pełna lektura czterech prac powyżej i przeszukanie baz filozoficznych.
2. Wybór formalizmu i szkic definicji.
3. Zebranie opublikowanych danych liczbowych o parach sąsiednich poziomów kwantyzacji jako ilustracji.
