# Odległości między poziomami kwantyzacji: Qwen2.5-0.5B-Instruct

Data: 3 grudnia 2026. Kod: `experiments/dump_probs.py`, `experiments/pairwise.py`. Surowe wyniki: `results/qwen2.5-0.5b_wikitext2.json`.

## Co policzono

Dziewięć plików z oficjalnego repozytorium `Qwen/Qwen2.5-0.5B-Instruct-GGUF` (fp16, q8_0, q6_k, q5_k_m, q5_0, q4_k_m, q4_0, q3_k_m, q2_k), llama-cpp-python 0.3.38 na CPU. Każdy model dostał te same identyfikatory tokenów: 32 fragmenty po 129 tokenów rozłożone równo po zbiorze testowym WikiText-2, razem 4096 pozycji. Dla każdej pozycji pełny rozkład następnego tokenu (151 936 pozycji słownika), dla każdej z 36 par średnia odległość wariacyjna (TV), średnia dywergencja Jensena-Shannona w bitach i odsetek pozycji z innym tokenem najbardziej prawdopodobnym. Przedziały 95% z bootstrapu po fragmentach (1000 losowań).

## Średnia TV

|        | fp16 | q8_0 | q6_k | q5_k_m | q5_0 | q4_k_m | q4_0 | q3_k_m | q2_k |
|--------|------|------|------|--------|------|--------|------|--------|------|
| fp16   | 0 | .026 | .033 | .071 | .096 | .090 | .175 | .134 | .180 |
| q8_0   | | 0 | .031 | .072 | .097 | .090 | .176 | .134 | .179 |
| q6_k   | | | 0 | .073 | .099 | .090 | .177 | .134 | .180 |
| q5_k_m | | | | 0 | .114 | .107 | .181 | .145 | .187 |
| q5_0   | | | | | 0 | .079 | .193 | .136 | .183 |
| q4_k_m | | | | | | 0 | .193 | .132 | .187 |
| q4_0   | | | | | | | 0 | .201 | .231 |
| q3_k_m | | | | | | | | 0 | .150 |
| q2_k   | | | | | | | | | 0 |

JS i niezgodność top-1 dają ten sam układ (top-1: fp16 do q8_0 3,4%, fp16 do q2_k 21%, q4_0 do q2_k 27%).

## Wynik

Przesłanka sorytu nie zachodzi. Drabina nie jest łańcuchem małych kroków. Suma kroków sąsiednich fp16→q8_0→q6_k→q5_k_m→q4_k_m→q3_k_m→q2_k wynosi 0,518 przy odległości końców 0,180. Od q5 w dół każdy poziom jest od swojego sąsiada mniej więcej tak samo daleko jak od fp16: q3_k_m ma 0,134 do fp16, 0,132 do q4_k_m i 0,150 do q2_k. Geometria jest gwiazdą z fp16 w środku: każda kwantyzacja to osobne, w przybliżeniu niezależne zaburzenie bazy, a nie kolejny krok po tej samej ścieżce.

Nieprzechodniość mimo to występuje, i to szeroko. Dla TV istnieje trójka a~b, b~c, nie a~c przy ε w przedziałach [0,031; 0,033), [0,071; 0,073), [0,090; 0,114), [0,132; 0,145), [0,150; 0,231), czyli na 53% zakresu od zera do największej odległości (JS: 73%, top-1: 55%). W bootstrapie relacja jest nieprzechodnia w co najmniej 95% losowań dla ε od 0,093 do 0,224. Jej źródłem jest rodzeństwo, a nie soryt: dwa pliki są blisko bazy i daleko od siebie. Przykłady: q5_k_m i q5_0 mają 0,071 i 0,096 do fp16, a 0,114 do siebie; q4_0 i q2_k mają 0,175 i 0,180 do fp16, a 0,231 do siebie.

Stosunek odległości między rodzeństwem do większej z ich odległości od bazy mieści się w obserwowanych parach między 1,0 a 1,3. Ograniczenie 2ε z nierówności trójkąta nie jest więc osiągane; wartości są bliższe temu, czego oczekiwałoby się po niezależnych zaburzeniach.

Trójka fp16, q8_0, q6_k jest prawie równoboczna (0,026; 0,031; 0,033) i przedziały bootstrapowe par fp16–q8_0 [0,0248; 0,0267] oraz q8_0–q6_k [0,0296; 0,0319] się nie pokrywają, ale okno nieprzechodniości ma tu szerokość 0,002. To jest dokładnie pasmo typu Halperna: tam o werdykcie decyduje próba, nie próg.

Pierwszy krok nie jest zerowy. fp16 do q8_0 to TV 0,026 i 3,4% pozycji z innym argmaxem, więc ε = 0 nie skleja nawet q8_0 z bazą.

## Co to znaczy dla tezy

Punkt 3 tezy (twierdzenia względem bazy dają tylko ograniczenie 2ε, a liczenie modeli wymaga dodatkowego wyboru) ma pokrycie empiryczne: przy ε = 0,10 pliki q8_0, q6_k, q5_k_m, q5_0 i q4_k_m są wszystkie „tym samym modelem co fp16”, a q5_k_m nie jest tym samym modelem co q5_0 ani q4_k_m. Retoryka sorytu („mały krok za małym krokiem”) jest natomiast fałszywa dla tej drabiny i trzeba ją zastąpić obrazem gwiazdy. To zmienia też rolę obiekcji o uprzywilejowanej bazie: w gwieździe baza jest naturalnym środkiem, więc praca musi powiedzieć, co tracimy, przyjmując tożsamość jako „ε od bazy”. Odpowiedź z danych: definicja zakotwiczona w bazie ratuje klasyfikację względem wzorca, ale nie zamienność wewnątrz klasy; tracimy niezależność od reprezentanta i kanoniczną indywiduację bez wskazanego centrum.

## Ograniczenia

Jeden model, jeden wydawca, jeden zbiór tekstów po angielsku, 4096 pozycji. Pliki tego wydawcy dla 0,5B są mało ściśnięte (q2_k ma 415 MB wobec 1266 MB fp16, czyli około 6,7 bita na wagę licząc po rozmiarze pliku), więc „klif poniżej 4 bitów” z literatury nie jest tu testowany; perpleksja rośnie tylko z 29,7 do 34,3. Odległości uśrednione po pozycjach ukrywają ogon: 99. percentyl TV dla pary fp16–q8_0 to 0,09, dla fp16–q2_k 0,74. Miara dotyczy rozkładów przy wymuszonym prefiksie, nie generowanych tekstów ani wyników zadań. Kolejność poziomów według odległości od bazy nie zgadza się z nazwami (q4_0 jest dalej niż q3_k_m), co jest cechą schematów kwantyzacji, nie błędem pomiaru: perpleksje układają się tak samo.
