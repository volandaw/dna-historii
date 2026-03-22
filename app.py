import streamlit as st
import json
import numpy as np
import pandas as pd

# --- KONFIGURACJA ---
st.set_page_config(page_title="DNA Historii", page_icon="🧬", layout="centered")

st.markdown("""
    <style>
    html, body, [class*="st-"] { font-size: 1.15rem; }
    h1 { font-size: 3rem !important; font-weight: 800 !important; }
    h2 { font-size: 2.2rem !important; font-weight: 700 !important; }
    h3 { font-size: 1.8rem !important; font-weight: 600 !important; }
    .char-bio { font-size: 1.2rem !important; font-weight: 500; color: #1a1a1a; line-height: 1.6; }
    .fact-box { padding: 15px 0 15px 25px; border-left: 3px solid #1a1a1a; margin: 20px 0; background-color: #f9f9f9; }
    .fact-label { text-transform: uppercase; font-size: 0.8rem; letter-spacing: 2px; color: #666; font-weight: bold; }
    .fact-text { font-size: 1.1rem; color: #000; font-style: italic; }
    .warning-box { padding: 15px; background-color: #fff5f5; border: 1px solid #ffc9c9; border-radius: 5px; color: #c92a2a; font-size: 0.95rem; margin-top: 20px; }
    </style>
    """, unsafe_allow_html=True)

def load_data():
    try:
        with open('postacie.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return []

characters = load_data()

def calculate_ocean(q):
    o = (q[4] + (8 - q[8])) / 2
    c = (q[2] + (8 - q[7])) / 2
    e = (q[0] + (8 - q[5])) / 2
    a = (q[1] + (8 - q[6])) / 2
    n = q[3]
    return {"O": o, "C": c, "E": e, "A": a, "N": n}

# --- WPROWADZENIE ---
if 'started' not in st.session_state:
    st.session_state.started = False

if not st.session_state.started:
    st.title("🧬 DNA Historii")
    st.subheader("Odkryj w sobie ślady wielkich przodków")
    st.markdown("""
    Czy zastanawiałeś się kiedyś, czyja odwaga, pasja lub sposób myślenia pulsuje w Twoich żyłach? 
    Wielkie postaci nie odeszły w niebyt – zostawiły swoje echa w strukturze ludzkich predyspozycji. 

    Analizując Twój profil, szukamy śladu, jaki wybitne osobowości przeszłości odcisnęły na współczesnych. Sprawdzamy, czy w Twoich zachowaniach można doszukać się cech podobnych do tych, które prowadziły przez życie wielkich wodzów, twórców czy odkrywców.
    
    *Pamiętaj: dziedziczymy nie tylko cechy chwalebne, ale i te trudne. Prawdziwa mądrość polega na uważnej obserwacji tych śladów w sobie.*
    """)
    if st.button("Rozpocznij analizę"):
        st.session_state.started = True
        st.rerun()

# --- BADANIE ---
else:
    st.title("Profil Predyspozycji")
    with st.form("test_form"):
        col1, col2 = st.columns(2)
        with col1:
            q1 = st.slider("Jestem duszą towarzystwa i wszędzie mnie pełno.", 1, 7, 4)
            q2 = st.slider("Ufam ludziom i wierzę w ich dobre intencje.", 1, 7, 4)
            q3 = st.slider("Cenię porządek, planowanie i jasne reguły.", 1, 7, 4)
            q4 = st.slider("Często analizuję swoje błędy i odczuwam napięcie.", 1, 7, 4)
            q5 = st.slider("Ciągle szukam nowych wyzwań i nieszablonowych idei.", 1, 7, 4)
        with col2:
            q6 = st.slider("Wolę spokój i pracę w samotności.", 1, 7, 4)
            q7 = st.slider("Nie boję się konfrontacji i twardo bronię swego.", 1, 7, 4)
            q8 = st.slider("Działam pod wpływem impulsu, bez planu.", 1, 7, 4)
            q9 = st.slider("Wolę sprawdzone i tradycyjne rozwiązania.", 1, 7, 4)
        
        submitted = st.form_submit_button("Generuj Profil")

    if submitted:
        user_scores = calculate_ocean([q1, q2, q3, q4, q5, q6, q7, q8, q9])
        
        # Ranking
        results = []
        for char in characters:
            dist = np.sqrt(sum((user_scores[k] - char["ocean"][k])**2 for k in "OCEAN"))
            match_pc = max(0, 100 - (dist * 7))
            results.append({**char, "match": match_pc})
        
        top_5 = sorted(results, key=lambda x: x['match'], reverse=True)[:5]
        
        st.header("Rezonans z Historią")
        for i, person in enumerate(top_5):
            with st.expander(f"{i+1}. {person['name']} — Zgodność: {int(person['match'])}%", expanded=(i==0)):
                st.markdown(f"<p class='char-bio'>{person['bio']}</p>", unsafe_allow_html=True)
                
                if 'human_side' in person:
                    st.markdown(f"""
                    <div class="fact-box">
                        <span class="fact-label">Zapis historyczny:</span><br>
                        <span class="fact-text">{person['human_side']}</span>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.write(f"**Rezonans:** {person['match_msg']}")
        
        st.markdown("""
        <div class="warning-box">
        <strong>Uwaga:</strong> Każdy ślad historyczny ma swoje jasne i ciemne strony. Wykorzystuj wiedzę o swoich predyspozycjach z rozwagą i pokorą.
        </div>
        """, unsafe_allow_html=True)

        if st.button("Powrót do startu"):
            st.session_state.started = False
            st.rerun()

    # --- STOPKA ---
# --- STOPKA MERYTORYCZNA ---
    st.write("---")
    with st.expander("🔬 Metodologia: Jak działamy?"):
        st.write("""
        Nasz algorytm to próba odczytania **Profilu Predyspozycji** poprzez matematyczne zestawienie danych.

        1. **Twój Kod:** Twoje odpowiedzi tworzą unikalny numer (np. 5-7-2-1-4). Wyobraź sobie, że to Twój osobisty "kod charakteru".
        2. **Wielka Biblioteka:** W naszej bazie mamy zapisane kody słynnych ludzi (np. kod Lema to 7-5-2-3-4). Są to **najbardziej prawdopodobne symulacje**, które osiągnęliśmy dzięki równoległej analizie trzech modeli językowych (AI).
        3. **Szukanie Bliźniaka:** Komputer porównuje Twój numer z numerami setek postaci historycznych. Im bardziej Twoje liczby przypominają liczby Einsteina czy Fridy Kahlo, tym silniejszy wykazują **rezonans**.

        Pamiętaj: to merytoryczna symulacja, która ma pomóc Ci odkryć potencjał Twojego charakteru w lustrze historii.
        """)
        