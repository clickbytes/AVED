# SMASH × FOUNDATION: wszystko policzone (gałąź, 2026-12-08)

Kod: `obliczenia.py` (V1, V2, inflacja z biegiem), `inflation_xi.py` (inflacja z ξ), `smash_foundation.py` (pierwszy rachunek). Uruchamiane na checkoutcie dessert. Oznaczenia: **[policzone]**, **[źródło Lx]**, **[pamięć]**, **[wniosek]**.

**Ten plik poprawia poprzedni.** W `CZEGO-SZUKAMY-galaz-2026-12-08.md` napisałem, że gałąź C1b (λ_Hσ > 0) „żyje”. To nieprawda: zabija ją ΔN_eff (punkt G1 niżej).

## G1 i N0: lektura

- **λ_Hσ > 0 (inflacja tylko polem ρ, HSI):** autorzy SMASH ją wykluczają. HSI daje tło kosmicznych aksjonów z ΔN_eff rzędu 1, a pomiar N_eff = 3.04 ± 0.18 na to nie pozwala. Do tego dogrzanie jest słabe: T_R ~ 10⁷ GeV [źródło L2, 1610.05040].
- **λ_Hσ < 0 (inflacja mieszana, HHSI):** T_R ~ 10¹⁰ GeV, symetria PQ zostaje przywrócona, aksjon jest ciemną materią przy f_A = 3 × 10¹⁰–1.2 × 10¹¹ GeV (m_A = 50–200 μeV), ΔN_eff ≈ 0.03 [źródło L2]. Warunek: λ̃_H > 0 przy wszystkich h. Jeśli λ̃_H biegnie jak w Modelu Standardowym, warunek nie może być spełniony i potrzeba większego δ, ≲ 0.1 [źródło L2, 1610.01639 §5.2–5.3].
- **N0 (czy to już było):** nie znalazłem pracy, która łączy SMASH ze stycznością albo z zasadą wielokrotnego punktu. Najbliższa jest dwupętlowa analiza SMASH (Das, Huitu, Kärkkäinen 2022). Przeszukanie nie było wyczerpujące.

## C1: FOUNDATION w wersji V1 (min λ_H = 0) [policzone]

Przy δ₀ = 0.01048, m_ρ = 10⁶ GeV kwarcyka doliny λ_H − δ(μ) jest **ujemna od 5.4 × 10¹⁰ do 7.3 × 10¹⁹ GeV** (δ rośnie po drodze do 0.0113). HHSI jest niestabilna, a HSI wyklucza ΔN_eff.

**Wynik: SMASH z FOUNDATION w wersji V1 nie istnieje, przy żadnym znaku.** Wcześniejszy „wybór znaku” prowadził prosto do wariantu, który zabijają dane.

## Analiza wyniku negatywnego: V2

V1 wymaga, żeby krytyczny był Higgs, czyli λ_H. Kiedy jednak σ ma ujemne sprzężenie z Higgsem, najbardziej płaskim kierunkiem całego potencjału jest dolina, a nie sam Higgs. Naturalne uogólnienie FOUNDATION brzmi więc: **krytyczny jest najbardziej płaski kierunek**, czyli min_μ λ̃_H(μ) = 0, gdzie λ̃_H = λ_H − λ_Hσ²/λ_σ (V2). Dla Modelu Standardowego V1 i V2 to to samo. Różnią się dopiero po dodaniu σ.

| m_ρ | δ₀** (V2) | dolina krytyczna przy | λ_H tam |
|---|---|---|---|
| 10⁵ GeV | 0.0590 | 8.0 × 10¹⁵ GeV | 0.076 |
| 10⁶ GeV | 0.0703 | 2.1 × 10¹⁵ GeV | 0.086 |
| 10⁷ GeV | 0.0815 | 6.2 × 10¹⁴ GeV | 0.097 |

[policzone] δ mieści się w przedziale SMASH (10⁻³–10⁻¹) [źródło L2]. Punkt krytyczny wypada przy 10¹⁵–10¹⁶ GeV, czyli przy skali wielkiej unifikacji. Nie wiem, czy to coś znaczy [wniosek].

## Inflacja z V2 (N* = 55) [policzone]

Kwarcyka inflatonu to λ̃_σ = λ_σ (1 − δ/λ_H). Przy V2 zmniejsza się ona przy skali inflacji o czynnik f = 0.01–0.04, więc goła wartość λ_σ jest 25–100 razy większa niż bez progu.

Wynik zależy od przepisu na skalę biegu. II: μ = φ/Ω, przepis standardowy. I: μ = φ.

| przepis | ξ_σ | n_s | r |
|---|---|---|---|
| II | 0.05 → 10⁴ | 0.964–0.965 | 0.015 → 0.0035 |
| I | 0.05 | 0.971–0.972 | 0.029–0.035 |
| I | 0.1 | 0.976 | 0.025–0.034 |
| I | 0.3 | 0.980–0.981 | 0.027–0.040 |

Dane: n_s = 0.9743 ± 0.0034 (P-ACT-LB) i r < 0.036–0.038 [źródło L1].

- **Przepis II:** n_s ≈ 0.965, czyli **napięcie około 2.8σ** z ACT. To ten sam problem, który mają wszystkie modele z plateau.
- **Przepis I:** okno ξ_σ ≈ 0.05–0.1 daje n_s = 0.971–0.976 przy r ≈ 0.025–0.034, **zgodne z oboma pomiarami**, ale tuż pod obecną granicą r.
- **Wybór przepisu jest teraz największą niepewnością całej gałęzi.** Rozstrzyga go pełny potencjał efektywny (Coleman–Weinberg) i dynamika dwóch pól, a nie wybór z ręki.

## Domknięcie układu: punkt stały m_ρ [policzone]

Iteracja m_ρ = √(2λ_σ(m_ρ)) f_A zbiega się dla każdej pary (ξ_σ, f_A):

| przepis, ξ_σ | f_A (GeV) | m_ρ | δ₀** | λ_σ | λ_Hσ |
|---|---|---|---|---|---|
| II, 0.05 | 3 × 10¹⁰ … 1.2 × 10¹¹ | 0.6–2.2 × 10⁶ GeV | 0.068–0.074 | 1.7–1.9 × 10⁻¹⁰ | −3.6 × 10⁻⁶ |
| II, 1 | to samo | 0.6–2.4 × 10⁷ GeV | 0.079–0.082 | ~2 × 10⁻⁸ | −4 × 10⁻⁵ |
| I, 0.05 | to samo | 0.7–2.6 × 10⁶ GeV | 0.069–0.075 | 2.3–2.8 × 10⁻¹⁰ | −4.3 × 10⁻⁶ |
| I, 0.1 | to samo | 1.3–4.7 × 10⁶ GeV | 0.072–0.078 | 0.8–0.9 × 10⁻⁹ | −8 × 10⁻⁶ |

(Wartości powyżej 10⁷ GeV są ekstrapolacją.)

**Bilans:**
- 4 niewiadome: v_σ, λ_σ, λ_Hσ, ξ_σ;
- 3 warunki: V2, A_s oraz Ω_A, który daje przedział, a nie punkt;
- pętla m_ρ się domyka;
- zostaje jeden parametr, ξ_σ ↔ r.

**Układ się spina.**

## G2: neutrina prawoskrętne [wniosek, oszacowanie]

Sprzężenie Diraca y_D² = 2 m_ν M/v² ≲ 10⁻⁴ (dla M ≲ 10¹¹ GeV) zmienia bieg λ_H o rząd 10⁻¹⁰, więc δ₀** się nie zmienia. W kierunku σ SMASH ogranicza ΣY⁴ przez λ_σ [źródło L2]. Większe λ_σ z V2 to ograniczenie luzuje.

## Co dalej (w kolejności ważności)

1. **Pełny potencjał efektywny dwóch pól (G3).** Rozstrzyga przepis I albo II, a z nim to, czy model zgadza się z ACT. To najważniejszy rachunek.
2. Sprawdzić λ_Hσ ~ 10⁻⁶–10⁻⁵ i czy jednopętlowe poprawki progowe nie przesuwają δ₀**. SMASH wspomina, że przy małych λ_Hσ liczą się poprawki jednopętlowe [źródło L2].
3. Przeczytać §6–7 pracy 1610.01639 na poziomie L3 (temperatura dogrzania dla λ_Hσ ~ 10⁻⁶).
4. Mapa: r(ξ_σ) × m_A(f_A) × n_s, z zasięgami LiteBIRD i haloskopów.
