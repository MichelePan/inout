import streamlit as st

# Configurazione della pagina
st.set_page_config(page_title="Calcolatore Variazione V5.1", layout="wide")

# --- CSS PER STILIZZAZIONE ---
st.markdown("""
<style>
    /* Stile per le celle di INPUT (Giallo cangiante) */
    .input-container {
        background: linear-gradient(135deg, #fff9c4 0%, #fff176 100%);
        padding: 10px;
        border-radius: 5px;
        border: 1px solid #fbc02d;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    /* Stile per le celle di OUTPUT (Ciano chiaro) */
    .output-container {
        background-color: #e0f7fa;
        padding: 15px 10px;
        border-radius: 5px;
        border: 1px solid #00bcd4;
        text-align: center;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        margin-bottom: 10px;
    }

    /* Etichette piccole sopra i valori */
    .cell-label {
        font-size: 0.8em;
        color: #555;
        margin-bottom: 5px;
        text-transform: uppercase;
        font-weight: bold;
    }

    /* Valore */
    .cell-value {
        font-size: 1.2em;
        font-weight: bold;
    }

    /* Testo rosso per negativi o OUT */
    .text-red {
        color: red;
    }

    /* Testo nero standard */
    .text-black {
        color: black;
    }
</style>
""", unsafe_allow_html=True)

# Funzione helper per creare input stilizzati (Giallo)
def styled_input(label, key, value=0.0):
    with st.container():
        st.markdown(f'<div class="input-container"><div class="cell-label">{label}</div>', unsafe_allow_html=True)
        val = st.number_input("", value=value, key=key, label_visibility="collapsed", format="%f")
        st.markdown('</div>', unsafe_allow_html=True)
    return val

# Funzione helper per creare output stilizzati (Ciano)
def styled_output(label, value, is_out=False):
    # Formattazione numero
    if isinstance(value, float):
        if value.is_integer():
            val_str = str(int(value))
        else:
            val_str = f"{value:.2f}"
    else:
        val_str = str(value)

    # Determinazione colore testo
    # OUT è sempre rosso (is_out=True), altrimenti rosso solo se negativo
    text_class = "text-red" if (value < 0 or is_out) else "text-black"

    html = f"""
    <div class="output-container">
        <div class="cell-label">{label}</div>
        <div class="cell-value {text_class}">{val_str}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

st.title("Calcolatore Aumento e Decremento Percentuale")

# ==========================================
# CALCOLATORE VARIAZIONE POSITIVA
# ==========================================
st.markdown("### Calcolatore Variazione Percentuale Positiva")

# Riga 1: START, END, INCR, VAR
c1, c2, c3, c4 = st.columns(4)

with c1:
    start_pos = styled_input("START", "start_pos")
with c2:
    end_pos = styled_input("END", "end_pos")
with c3:
    incr_display_pos = st.empty()
with c4:
    var_display_pos = st.empty()

# Riga 2: QTY, LQY CMD, P/L (rinominato), HYP
c5, c6, c7, c8 = st.columns(4)

with c5:
    qty_pos = styled_input("QTY", "qty_pos", value=0)
with c6:
    lqy_display_pos = st.empty()
with c7:
    # Modifica: N/P/L rinominato in P/L
    pl_display_pos = st.empty()
with c8:
    hyp_pos = styled_input("HYP", "hyp_pos")

# Riga 3: OUT, RES, VAL
c9, c10, c11 = st.columns(3)

with c9:
    out_display_pos = st.empty()
with c10:
    res_display_pos = st.empty()
with c11:
    val_display_pos = st.empty()

# --- NUOVE RIGHE AGGIUNTE ---

# Riga 4: OUT/F, CST, GR/INC, GR/P/L, ATX%
c12, c13, c14, c15, c16 = st.columns(5)

with c12:
    out_f_input = styled_input("OUT/F", "out_f")
with c13:
    cst_display = st.empty()
with c14:
    gr_inc_display = st.empty()
with c15:
    gr_pl_display = st.empty()
with c16:
    atx_input = styled_input("ATX%", "atx")

# Riga 5: TX, N/P/L, N/INC, DIFF
c17, c18, c19, c20 = st.columns(4)

with c17:
    tx_display = st.empty()
with c18:
    n_pl_display = st.empty() # Nuova cella N/P/L
with c19:
    n_inc_display = st.empty()
with c20:
    diff_display = st.empty()

st.markdown("---")

# ==========================================
# CALCOLATORE VARIAZIONE NEGATIVA
# ==========================================
st.markdown("### Calcolatore Variazione Percentuale Negativa")

# Riga 1: START, END, INCR, VAR
n1, n2, n3, n4 = st.columns(4)

with n1:
    start_neg = styled_input("START", "start_neg")
with n2:
    end_neg = styled_input("END", "end_neg")
with n3:
    incr_display_neg = st.empty()
with n4:
    var_display_neg = st.empty()

# Riga 2: QTY, LQY CMD, N/P/L
n5, n6, n7, n8 = st.columns([1, 1, 1, 1])

with n5:
    qty_neg = styled_input("QTY", "qty_neg", value=0)
with n6:
    lqy_display_neg = st.empty()
with n7:
    npl_display_neg = st.empty()
# n8 vuoto per allineamento

# ==========================================
# PULSANTE CALCOLA / RESET
# ==========================================
st.markdown("---")
col_btn = st.columns([1, 2, 1])[1]
calculate = col_btn.button("CALCOLA/RESET", use_container_width=True, type="primary")

if calculate:
    # --- LOGICA CALCOLO POSITIVO ---

    # 1. INCR: differenza tra END e START
    val_incr_pos = end_pos - start_pos

    # 2. VAR: valore incremento percentuale
    val_var_pos = 0.0
    if start_pos != 0:
        val_var_pos = (val_incr_pos / start_pos) * 100

    # 3. LQY CMD: moltiplicazione tra START e QTY
    val_lqy_pos = start_pos * qty_pos

    # 4. P/L (ex N/P/L): (END * QTY) - LQY CMD
    val_pl_pos = (end_pos * qty_pos) - val_lqy_pos

    # 5. OUT: divisione tra LQY CMD e HYP
    val_out_pos = 0.0
    if hyp_pos != 0:
        val_out_pos = val_lqy_pos / hyp_pos

    # 6. RES: differenza tra QTY e OUT
    val_res_pos = qty_pos - val_out_pos

    # 7. VAL: moltiplicazione tra HYP e OUT
    val_val_pos = hyp_pos * val_out_pos

    # --- LOGICA NUOVE CELLE POSITIVE ---

    # 8. CST: START * OUT/F
    val_cst = start_pos * out_f_input

    # 9. GR/INC: HYP * OUT/F
    val_gr_inc = hyp_pos * out_f_input

    # 10. GR/P/L: GR/INC - CST
    val_gr_pl = val_gr_inc - val_cst

    # 11. TX: (GR/P/L * ATX%) / 100
    val_tx = (val_gr_pl * atx_input) / 100

    # 12. N/P/L (Nuovo): GR/P/L - TX
    val_n_pl = val_gr_pl - val_tx

    # 13. N/INC: GR/INC - TX
    val_n_inc = val_gr_inc - val_tx

    # 14. DIFF: N/INC - LQY CMD (MODIFICA APPLICATA QUI)
    val_diff = val_n_inc - val_lqy_pos


    # --- VISUALIZZAZIONE RISULTATI POSITIVI ---

    # Riga 1
    with c3:
        styled_output("INCR", val_incr_pos)
    with c4:
        styled_output("VAR", val_var_pos)

    # Riga 2
    with c6:
        styled_output("LQY CMD", val_lqy_pos)
    with c7:
        styled_output("P/L", val_pl_pos) # Etichetta aggiornata

    # Riga 3
    with c9:
        styled_output("OUT", val_out_pos, is_out=True)
    with c10:
        styled_output("RES", val_res_pos)
    with c11:
        styled_output("VAL", val_val_pos)

    # Nuove Righe
    with c13:
        styled_output("CST", val_cst)
    with c14:
        styled_output("GR/INC", val_gr_inc)
    with c15:
        styled_output("GR/P/L", val_gr_pl)

    with c17:
        styled_output("TX", val_tx)
    with c18:
        styled_output("N/P/L", val_n_pl)
    with c19:
        styled_output("N/INC", val_n_inc)
    with c20:
        styled_output("DIFF", val_diff)


    # --- LOGICA CALCOLO NEGATIVO ---

    # 1. INCR: differenza tra END e START
    val_incr_neg = end_neg - start_neg

    # 2. VAR: valore decremento percentuale
    val_var_neg = 0.0
    if start_neg != 0:
        val_var_neg = (val_incr_neg / start_neg) * 100

    # 3. LQY CMD: moltiplicazione tra START e QTY
    val_lqy_neg = start_neg * qty_neg

    # 4. N/P/L: (END * QTY) - LQY CMD
    val_npl_neg = (end_neg * qty_neg) - val_lqy_neg

    # Visualizzazione Risultati Negativi
    with n3:
        styled_output("INCR", val_incr_neg)
    with n4:
        styled_output("VAR", val_var_neg)
    with n6:
        styled_output("LQY CMD", val_lqy_neg)
    with n7:
        styled_output("N/P/L", val_npl_neg)

else:
    # I placeholder rimangono vuoti in attesa del calcolo
    pass