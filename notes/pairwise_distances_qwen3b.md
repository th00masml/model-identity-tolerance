# Odległości między poziomami kwantyzacji: Qwen2.5-3B-Instruct, WikiText-2

Data: 3 grudnia 2026. Wyniki: `results/qwen2.5-3b_wikitext2.json`. Kod: `experiments/`. Przebiegi na polskich recenzjach, kodzie i ARC-Challenge są w toku.

## Co policzono

13 plików z `bartowski/Qwen2.5-3B-Instruct-GGUF`: f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M, IQ3_M, Q3_K_S, IQ3_XS, Q2_K, IQ2_M. Pięć ostatnich poza Q3_K_M ma poniżej 4 bitów na wagę licząc po rozmiarze pliku (IQ3_M 3,86; Q3_K_S 3,77; IQ3_XS 3,61; Q2_K 3,30; IQ2_M 2,96). Te same 4096 pozycji WikiText-2 co dla 0,5B, 78 par, CPU. Perpleksja: f16 17,45; Q8_0 17,48; Q4_K_M 18,01; Q3_K_M 23,95; IQ3_M 19,25.

## Średnia TV do bazy f16

Q8_0 0,024; Q6_K 0,069; Q5_K_M 0,075; Q4_K_M 0,099; IQ4_XS 0,113; Q4_0 0,136; IQ3_M 0,178; IQ3_XS 0,193; Q3_K_M 0,244; Q2_K 0,271; Q3_K_S 0,279; IQ2_M 0,309.

## Wynik

Gwiazda się potwierdza, i to w ostrzejszej postaci. Odległość między dwoma plikami jest prawie równa większej z ich odległości do bazy: Q3_K_M ma 0,244 do f16 i 0,244 do 0,246 do Q8_0, Q6_K, Q5_K_M i Q4_K_M. Geometria jest bliska ultrametrycznej, a relacja progowa bliska przechodniej.

Pary rodzeństwa łamią ją w stopniu umiarkowanym. Największy stosunek odległości między rodzeństwem do większej z odległości od bazy to 1,21 (Q4_0 i IQ3_M: 0,136 i 0,178 do bazy, 0,216 do siebie); dla 0,5B było 1,28. Do granicy 2 jest daleko.

Statystyki na siatce 120 wartości ε, bootstrap 1000 replik po fragmentach z ponownym wyznaczeniem A_b:

| miara | max κ_b | max κ | udział siatki z P(κ_b>1) ≥ 0,95 | z P(κ>1) ≥ 0,95 |
|---|---|---|---|---|
| TV | 1,20 | 1,27 | 35% | 39% |
| top-1 | 1,21 | 1,27 | 23% | 32% |
| JS | 1,39 | 1,48 | 41% | 45% |

κ_b oscyluje wokół 1: przekracza 1 za każdym razem, gdy do A_b wchodzi nowy plik odległy od starych, i wraca poniżej, gdy ε go dogania. Przykłady dla TV: ε = 0,141, |A_b| = 7, κ_b = 1,14; ε = 0,200, |A_b| = 9, κ_b = 1,12, P = 1,00; ε = 0,170, |A_b| = 7, κ_b = 0,94.

Rodzeństwo tego samego schematu jest skorelowane. Q3_K_M i Q3_K_S mają 0,244 i 0,279 do bazy, a 0,209 do siebie; IQ3_M i IQ3_XS mają 0,178 i 0,193 do bazy, a 0,177 do siebie. Pliki pochodne bywają więc bliższe sobie niż wzorcowi, co jest drugim sposobem, w jaki zakotwiczenie w bazie rozmija się z zamiennością: baza nie jest środkiem klasy, tylko jej skrajem.

Klif poniżej 4 bitów istnieje, ale zależy od schematu, nie od liczby bitów: IQ3_M przy 3,86 bita ma TV 0,178, Q3_K_M przy 4,12 bita ma 0,244.

## Co to znaczy dla pracy

Zjawisko jest realne i stabilne w bootstrapie, ale małe: naruszenia zamienności sięgają 20 do 30% ε, nie 100%. Praca nie może twierdzić, że tożsamość zakotwiczona w bazie jest w praktyce daleka od zamienności dla rozkładów następnego tokenu. Może twierdzić, że (a) dla jednej trzeciej progów klasa zaakceptowana względem bazy nie jest wewnętrznie spójna z prawdopodobieństwem bootstrapowym co najmniej 0,95, (b) werdykt zmienia się niemonotonicznie z ε, (c) struktura błędu zależy od schematu kwantyzacji. Czy to wystarczy, rozstrzygnie metryka zadaniowa: d_err na ARC może mieć zupełnie inną geometrię niż TV.

## Ograniczenia

Jedna rodzina modeli, jeden tekst w tym pliku, CPU. Siatka ε zaczyna się tuż poniżej najmniejszej odległości, więc udziały procentowe zależą od jej zakresu.

## Uzupełnienie: polski tekst, kod, ARC-Challenge

Wyniki: `results/qwen2.5-3b_polemo2_pl.json`, `_humaneval_code.json`, `_arc.json`. Teksty po 16 fragmentów (2048 pozycji), ARC 200 pytań zero-shot.

| zbiór, miara | max stosunek rodzeństwa | max κ_b | max κ | siatka z κ_b>1 (punktowo) | z P(κ_b>1) ≥ 0,95 | z P(κ>1) ≥ 0,95 |
|---|---|---|---|---|---|---|
| WikiText-2, TV | 1,21 | 1,20 | 1,27 | 57% | 35% | 39% |
| PolEmo2 (pl), TV | 1,22 | 1,21 | 1,24 | 42% | 19% | 26% |
| HumanEval (kod), TV | 1,27 | 1,26 | 1,50 | 53% | 6% | 17% |
| ARC, d_err | 2,00 | 1,70 | 1,70 | 78% | 0% | 33% |

Na trzech tekstach obraz jest ten sam: prawie ultrametryczna gwiazda, κ_b do około 1,2 do 1,3.

Na decyzjach jednostkowych naruszenie jest większe. d_err do bazy: Q8_0 0,010; Q6_K 0,010; Q5_K_M 0,025; Q4_K_M 0,045; IQ4_XS 0,060; Q4_0 0,085; IQ3_M 0,095; IQ3_XS 0,115; Q3_K_M 0,135; Q3_K_S 0,165; Q2_K 0,230; IQ2_M 0,230. κ_b sięga 1,70 i punktowo przekracza 1 na 78% siatki. Przykłady: Q2_K i IQ2_M różnią się od bazy na 23% pytań każdy, a od siebie na 32%; przy ε = 0,098 klasa A_b ma 8 plików i κ_b = 1,37.

Tego wyniku nie można jeszcze twierdzić: przy 200 pytaniach P(κ_b>1) nigdy nie osiąga 0,95 (maksymalnie około 0,9). Globalne P(κ>1) ≥ 0,95 zachodzi na 33% siatki. Stosunek 2,00 dla pary Q8_0 i Q6_K to 2 i 2 pytania wobec 4, czyli szum. Potrzebna jest większa próba (przebieg 7B ma 1000 pytań).

Trafność ukrywa niezgodność. f16, Q8_0, Q4_K_M i Q4_0 mają tę samą trafność 0,855, a Q4_0 odpowiada inaczej niż f16 na 8,5% pytań i Q4_K_M na 4,5%. To jest przypadek "ten sam wynik zagregowany, inne decyzje jednostkowe".

Na polskim tekście kwantyzacje K z trzech bitów się załamują: Q3_K_M ma TV 0,559 do bazy, Q3_K_S 0,583, podczas gdy Q2_K ma 0,424, a IQ3_M 0,255. Na angielskim Q3_K_M miało 0,244. Odległość od bazy zależy więc silnie od rozkładu testów, a kolejność plików zmienia się między językami; reżim z ε ustalonym na angielskim tekście zalicza do klasy bazy pliki, które na polskim są od niej dalej niż Q2_K.
