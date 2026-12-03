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

Teza po lekturze Halperna i arXiv 2608.11225 (szczegóły: `notes/halpern_and_2608_11225.md`). Wcześniejsze sformułowanie przez średnicę zbioru miało wadę: "zbiór S to jeden model przy ε" jest zawsze dobrze określone. Zawieść może indywiduacja, czyli podział artefaktów na modele.

1. Przy ustalonym reżimie (rozkład testów, pseudometryka, ε) relacja progowa jest przechodnia na zbiorze artefaktów dokładnie wtedy, gdy każda składowa spójna ma średnicę co najwyżej ε, czyli gdy istnieje jedyny podział na maksymalne zbiory o średnicy ε. To elementarny lemat.
2. Gdy warunek zachodzi, sam reżim ustala "ten sam model". Przy ε = 0 zachodzi zawsze (Nixon, arXiv 2603.21399: iloraz kanoniczny).
3. Gdy nie zachodzi, twierdzenie względem punktu odniesienia jest nadal dobrze określone, ale daje tylko ograniczenie 2ε między dwoma artefaktami, które oba przechodzą; liczenie modeli wymaga wyboru, którego reżim nie dokonuje.
4. Werdykty na skończonej próbie dodają osobne pasmo niepewności wokół ε. To jest przypadek, który obejmuje Halpern; samego progu jego argument nie dotyka.
5. Niekanoniczność ma dwa źródła: wybór klasy testów (zawsze) oraz ε > 0 (to psuje podział).

Punkty 1 do 5 to wnioskowanie własne z lektury, nie wynik ze źródeł.

Otwarte zarzuty: (a) praktyka ma uprzywilejowany punkt odniesienia (wydane wagi bazowe); (b) zależność od reprezentacji relatów; (c) pustość empiryczna, jeśli realne drabiny mają duży pierwszy krok i urwisko. O (c) rozstrzyga obliczenie odległości między sąsiednimi poziomami i powinno poprzedzić pisanie.

Do przeczytania przed zgłoszeniem: Silk 2026 (Mind), Bonnay i Égré 2007 "Vagueness and Introspection", wersja czasopismowa Halperna (RSL 1(4), 530-547, DOI 10.1017/S1755020308090084) wraz z corrigendum z 2009.

Niesprawdzone: Google Scholar, DBLP, ACM DL, OpenReview; arXiv 2608.11225; teksty OpenSSF, NIST, ISO; literatura o regresji modeli (Bansal, Yan, Milani Fard). Część klasycznych cytowań (Luce 1956, Zeeman 1962, Goodman 1951 i inne) podana z pamięci.

## Następne kroki

1. Zrobione (3 grudnia 2026): odległości między poziomami kwantyzacji Qwen2.5-0.5B, zob. `notes/pairwise_distances_qwen05b.md`. Soryt nie zachodzi, drabina jest gwiazdą wokół fp16; nieprzechodniość występuje na ponad połowie zakresu ε i pochodzi od par rodzeństwa. Do powtórzenia na większym modelu z plikami poniżej 4 bitów na wagę i na tekście innym niż angielska Wikipedia.
2. Wybrać formalizm i naszkicować definicje.

## Użycie AI

W projekcie korzystam z asystenta AI (Claude, Anthropic). Służył do przeszukiwania i streszczania literatury, do pisania i poprawiania kodu, do uruchamiania eksperymentów oraz do redagowania notatek; w rozmowie z nim powstawały też kolejne sformułowania tezy. Kierunek pracy, wybór tematu, decyzje o tym, co przyjąć, a co odrzucić, oraz odpowiedzialność za treść są moje. Zaplecze z logiki matematycznej, semantyki i filozofii języka, na którym praca się opiera, jest moje. Wszystko, co pochodzi z AI, traktuję jako materiał do sprawdzenia: cytowania oznaczone jako niesprawdzone pozostają takie, dopóki nie zweryfikuję ich w źródle.
