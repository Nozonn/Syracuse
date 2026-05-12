import streamlit as st
import matplotlib.pyplot as plt

def suite_syracuse(n):
    seq = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3*n + 1
        seq.append(n)
    return seq

st.title("🌀 Vol de Syracuse (Conjecture de Collatz)")

nombre = st.number_input("Entrez un nombre de départ :", 
                         min_value=1, value=27, step=1)

if st.button("Afficher le vol"):
    seq = suite_syracuse(nombre)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(seq, 'b-o', linewidth=2, markersize=4)
    ax.set_title(f"Suite de Syracuse pour {nombre} — {len(seq)-1} étapes")
    ax.set_xlabel("Étapes")
    ax.set_ylabel("Valeur")
    ax.grid(True)
    
    if max(seq) > 10000:
        ax.set_yscale('log')
    
    st.pyplot(fig)
    
    st.success(f"✅ Atteint 1 en **{len(seq)-1} étapes** | Valeur max : **{max(seq):,}**")
