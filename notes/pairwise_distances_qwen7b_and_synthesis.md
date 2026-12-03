# Qwen2.5-7B-Instruct i zestawienie trzech modeli

Data: 3 grudnia 2026. Wyniki 7B: `results/qwen2.5-7b_*.json`, policzone na RTX 4090, llama-cpp-python 0.3.4 (cu124). Przebiegi 0,5B i 3B liczone na CPU, llama-cpp-python 0.3.38. Porównania między plikami są zawsze w obrębie jednej wersji runtime'u.

## 7B: 13 plików, 78 par

Perpleksja f16: WikiText-2 15,36; polskie recenzje 22,39; kod 3,66. Trafność ARC (1000 pytań): f16 0,887; Q8_0 0,891; Q6_K 0,891; Q5_K_M 0,888; Q4_K_M 0,888; IQ4_XS 0,884; Q4_0 0,882; IQ3_M 0,869; Q3_K_S 0,864; IQ3_XS 0,864; Q3_K_M 0,850; Q2_K 0,837; IQ2_M 0,828.

| zbiór, miara | max κ_b | max κ | siatka z κ_b>1 (punktowo) | z P(κ_b>1) ≥ 0,95 | z P(κ>1) ≥ 0,95 |
|---|---|---|---|---|---|
| WikiText-2, TV | 1,26 | 1,39 | 69% | 47% | 61% |
| PolEmo2 (pl), TV | 1,25 | 1,39 | 67% | 45% | 58% |
| HumanEval (kod), TV | 1,22 | 1,33 | 61% | 9% | 48% |
| ARC, d_err (1000) | 1,27 | 1,35 | 62% | 0% | 13% |

d_err do bazy: Q8_0 0,005; Q6_K 0,010; Q5_K_M 0,018; Q4_K_M 0,030; IQ4_XS 0,038; Q4_0 0,046; IQ3_M 0,054; IQ3_XS 0,068; Q3_K_M 0,086; Q3_K_S 0,089; Q2_K 0,125; IQ2_M 0,131.

## Rozstrzygnięcia

1. Metryka zadaniowa nie ma innej geometrii niż rozkłady. Na 1000 pytań κ_b dla d_err osiąga 1,27, tak jak dla TV. Wartość 1,70 z 3B na 200 pytaniach była szumem małej próby. Nawet przy 1000 pytań P(κ_b>1) nie osiąga 0,95 (maksymalnie 0,93), bo liczby niezgodnych pytań to dziesiątki.

2. Załamanie kwantyzacji K na polskim tekście z 3B się nie powtarza. W 7B Q3_K_M ma TV 0,126 na angielskim i 0,164 na polskim, kolejność plików jest ta sama w obu językach. Efekt z 3B jest własnością tamtych plików, nie ogólną zależnością od języka.

3. Regularność, która powtarza się wszędzie: odległość między dwiema kwantyzacjami nie przekracza pierwiastka z sumy kwadratów ich odległości do bazy. Dla wszystkich par niebazowych, d(x,y) / sqrt(d(x,b)² + d(y,b)²):

| przebieg | miara | mediana | min | max |
|---|---|---|---|---|
| 0,5B WikiText | TV | 0,95 | 0,60 | 0,99 |
| 3B WikiText | TV | 0,93 | 0,56 | 1,00 |
| 3B polski | TV | 0,93 | 0,46 | 1,00 |
| 3B kod | TV | 0,93 | 0,62 | 0,99 |
| 7B WikiText | TV | 0,95 | 0,70 | 1,00 |
| 7B polski | TV | 0,96 | 0,59 | 1,00 |
| 7B kod | TV | 0,95 | 0,67 | 1,00 |
| 7B ARC | d_err | 0,97 | 0,74 | 1,12 |
| 3B ARC (200) | d_err | 0,96 | 0,63 | 1,41 |

Kwantyzacje zachowują się jak niemal niezależne zaburzenia bazy, lekko dodatnio skorelowane (mediana poniżej 1), silniej w obrębie jednego schematu (minima 0,46 do 0,74 to pary typu Q3_K_M i Q3_K_S). Stąd wynika, że κ_b jest w praktyce ograniczone przez √2 ≈ 1,41, a nie przez 2, i że obserwowane maksimum 1,2 do 1,3 to √2 pomniejszone o korelację. Prawie ultrametryczny wygląd macierzy jest tym samym faktem: gdy jedna odległość jest dużo większa od drugiej, pierwiastek z sumy kwadratów jest bliski większej z nich.

4. Zagregowana trafność ukrywa niezgodność, ale w 7B skala jest mała: Q5_K_M i Q4_K_M mają trafność 0,888 wobec 0,887 dla f16 i różnią się od niej na 1,8% i 3,0% pytań.

## Co to znaczy dla pracy

Teza "tożsamość zakotwiczona w bazie nie daje zamienności" jest prawdziwa jakościowo i ilościowo słaba. Trzy modele, cztery zbiory i trzy miary dają ten sam obraz: przekroczenie progu o 20 do 30%, z górną granicą √2. Recenzent, który zaproponuje "ε od bazy, z marginesem √2", ma za sobą dane. Główny przypadek empiryczny pracy w obecnej postaci nie istnieje.

To, co dane wspierają, to twierdzenie pozytywne i ilościowe: w drabinach kwantyzacji test względem bazy z progiem ε gwarantuje empirycznie wzajemną odległość co najwyżej √2·ε, wobec 2ε z nierówności trójkąta, a odstępstwa w dół mierzą wspólną strukturę błędu między schematami. To jest wynik o geometrii rodziny, nie o załamaniu tożsamości.

Do sprawdzenia, zanim uzna się to za ogólne: inne rodziny modeli (nie Qwen), pliki od innych wydawców dla tego samego poziomu (materiał z NLTK mówi, że różnią się zachowaniem) oraz pochodne niebędące kwantyzacją (fine-tune, merge), gdzie niezależność zaburzeń nie ma powodu zachodzić i κ_b może być duże.
