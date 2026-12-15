import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Mientras esperás tu nota...",
    page_icon="🎓",
    layout="centered"
)

# Inicialización del estado de navegación
if "paso" not in st.session_state:
    st.session_state.paso = "portada"
if "rama" not in st.session_state:
    st.session_state.rama = None
if "mitos_vistos" not in st.session_state:
    st.session_state.mitos_vistos = []

def ir_a(nuevo_paso, rama=None):
    st.session_state.paso = nuevo_paso
    if rama is not None:
        st.session_state.rama = rama
    st.rerun()

# Estilos sutiles para mejorar la lectura
st.markdown("""
    <style>
    .stButton > button {
        width: 100%;
        text-align: left;
        padding: 0.75rem 1rem;
        border-radius: 8px;
        margin-bottom: 0.4rem;
    }
    .destacado {
        padding: 1rem;
        border-left: 4px solid #1f77b4;
        background-color: rgba(31, 119, 180, 0.08);
        border-radius: 4px;
        margin: 1rem 0;
    }
    .reflexion {
        padding: 1rem;
        border-left: 4px solid #2e7d32;
        background-color: rgba(46, 125, 50, 0.08);
        border-radius: 4px;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 0. PORTADA GANCHO
# ---------------------------------------------------------
if st.session_state.paso == "portada":
    st.title("🎓 Mientras esperás tu nota...")
    st.subheader("Un recorrido rápido en el pasillo antes de que llamen por orden alfabético.")
    
    st.write(
        "Tenés la libreta en la mano, repasaste los últimos apuntes y faltan unos minutos "
        "para pasar a la instancia oral o esperar que corrijan tu parcial. Aprovechá este rato "
        "para abrir unas puertas y contrastar lo que circula en redes y pasillos con datos y reflexiones."
    )
    
    st.info("⏱️ Duración estimada: 4 a 5 minutos. Elegí tu propio camino.")
    
    if st.button("🚪 Entrar al pasillo", type="primary"):
        ir_a("pregunta_inicial")

# ---------------------------------------------------------
# 1. PUERTA DISPARADORA: ¿SÍ O NO?
# ---------------------------------------------------------
elif st.session_state.paso == "pregunta_inicial":
    st.progress(15, text="Paso 1 de 6: La puerta del aula")
    st.header("En el aula o en el pasillo...")
    st.write(
        "A veces la mesa se suspende por paro y a veces el equipo docente decide tomar el examen "
        "igual, pero abre unos minutos antes para compartir una palabra sobre lo que está pasando "
        "en la universidad pública y por qué no quedarse callados."
    )
    
    st.subheader("¿Sabías que estamos en medio de un paro universitario?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ SÍ, lo sabía", type="primary"):
            ir_a("rama_a_1", rama="A")
    with col2:
        if st.button("❌ NO, no tenía idea"):
            ir_a("rama_b_1", rama="B")

# ---------------------------------------------------------
# RAMA A: PARA QUIENES RESPONDEN "SÍ"
# ---------------------------------------------------------
elif st.session_state.paso == "rama_a_1":
    st.progress(30, text="Paso 2 de 6: Poner a prueba lo que sabés")
    st.header("Rama A: Contrastando lo que escuchaste")
    st.write(
        "Si ya sabías del paro, seguramente leíste titulares o escuchaste opiniones en redes. "
        "**¿Cuál de estas frases creés que explica mejor lo que está pasando?**"
    )
    
    if st.button("A1. 'Es un reclamo salarial, pero los rectores ya cerraron un acuerdo con el Gobierno, así que ya está resuelto.'"):
        ir_a("rama_a_1_feedback_a1")
    if st.button("A2. 'Es un conflicto de fondo: el ajuste afecta salarios, becas, comedor, insumos, ciencia y la calidad de lo que estudiamos.'"):
        ir_a("rama_a_1_feedback_a2")
    if st.button("A3. 'Paran para presionar, pero el presupuesto subió más que la inflación y el problema es que no se dejan auditar.'"):
        ir_a("rama_a_1_feedback_a3")

elif st.session_state.paso == "rama_a_1_feedback_a1":
    st.progress(45, text="Paso 3 de 6: Revisando la letra chica")
    st.warning("🔍 ¡Frená y revisá la letra chica del acuerdo!")
    st.write(
        "Es cierto que el Consejo Interuniversitario Nacional (CIN) anunció un entendimiento con sectores "
        "del Senado por unos **$9,7 billones** para 2027 (combinando presupuesto directo y prórroga de "
        "exenciones de aportes patronales). Pero **ese acuerdo no resuelve el problema**:"
    )
    st.markdown("""
    1. **Queda por debajo del piso calculado:** El monto está por debajo de los **$10 a $11 billones** que el propio sistema había estimado como piso necesario para cumplir integralmente la Ley de Financiamiento Universitario.
    2. **No devuelve lo perdido:** Proyecta una recomposición hacia adelante (desde enero de 2027, estimada en torno al 31%-34% para empatar pérdida reciente), pero **no compensa los ~12 sueldos perdidos** acumulados entre 2024 y 2026.
    3. **Deja afuera pilares clave:** No incluye el aumento de **becas estudiantiles** ni revierte la caída en **Ciencia y Tecnología** (que bajó al **0,18% del PBI** frente al **0,30% de 2023**).
    4. **Riesgo político:** Depende de su sanción definitiva en el Senado sin cambios y bajo la advertencia previa del Ejecutivo de vetar artículos si se altera su esquema fiscal.
    """)
    if st.button("Continuar al siguiente paso ➡️", type="primary"):
        ir_a("rama_a_2")

elif st.session_state.paso == "rama_a_1_feedback_a2":
    st.progress(45, text="Paso 3 de 6: Diagnóstico acertado")
    st.success("🎯 ¡Vas por buen camino!")
    st.write(
        "Identificaste el núcleo del problema: el conflicto no es un episodio aislado ni afecta a un solo sector. "
        "Tras más de 400 días sin cumplimiento pleno de la **Ley 27.795 de Financiamiento Universitario** "
        "(sancionada, vetada, insistida por el Congreso en 2025 y luego suspendida por decreto presidencial) y tres años "
        "de recortes de partidas, el impacto alcanza a los salarios docentes y nodocentes, las becas, la comida en el "
        "comedor, el mantenimiento edilicio, la compra de insumos y la ciencia."
    )
    if st.button("Continuar al siguiente paso ➡️", type="primary"):
        ir_a("rama_a_2")

elif st.session_state.paso == "rama_a_1_feedback_a3":
    st.progress(45, text="Paso 3 de 6: Alerta de desinformación")
    st.error("⚠️ ¡Alerta de dato engañoso!")
    st.write("Esa frase junta dos argumentos muy repetidos en redes y medios que se caen al mirar los números y la ley:")
    st.markdown("""
    * **Presupuesto nominal vs. real:** Aunque en pesos haya más billetes por la inflación acumulada, en **términos reales** (poder de compra) el presupuesto cayó más de un 30%-40% respecto de 2023. Aplicar la Ley 27.795 representaba apenas entre el **0,14% y el 0,23% del PBI**.
    * **Auditorías:** La auditoría externa está fijada por ley y la realiza la **AGN** (un organismo del Estado). Decir que no se dejan auditar carece de sustento y es contradictorio.
    """)
    if st.button("Profundizar en el bloque de Auditorías y desinformación ➡️", type="primary"):
        ir_a("bloque_auditorias")

elif st.session_state.paso == "rama_a_2":
    st.progress(60, text="Paso 4 de 6: Diciembre, mesas y postura oficial")
    st.header("La pregunta del pasillo: ¿Por qué en diciembre y qué dice el Gobierno?")
    st.write(
        "Un compañero pregunta por qué se suspenden mesas o se hace paro en diciembre. A la vez, en los medios "
        "funcionarios como el subsecretario de Políticas Universitarias, Alejandro Álvarez, sostienen que las medidas "
        "perjudican a los estudiantes, responden a intereses sindicales o corporativos y chocan con el equilibrio fiscal."
    )
    st.write("**¿Cómo contrastás ese planteo?**")
    
    if st.button("1. Analizar el sentido de la medida en diciembre y el contraste con el discurso oficial"):
        ir_a("rama_a_2_contraste")
    if st.button("2. Ver los datos de salarios y gremios (CONADU, FEDUN, FATUN y CEPA)"):
        ir_a("datos_salarios")

elif st.session_state.paso == "rama_a_2_contraste":
    st.info("⚖️ Contraste entre el discurso oficial y la realidad universitaria")
    st.markdown("""
    * **Sobre el "perjuicio a los estudiantes":** Nadie niega que una mesa suspendida genera incertidumbre o demoras. Sin embargo, el daño estructural ocurre cuando el ajuste expulsa docentes, recorta becas, afecta el comedor, el mantenimiento o los insumos y dificulta que compañeros puedan sostener sus estudios. Además, en diciembre ya terminó el cursado regular; en muchos casos se trata de instancias de acreditación con acatamiento desigual según cátedras y facultades, o equipos que deciden tomar el examen igual mientras visibilizan el conflicto antes de empezar.
    * **Sobre la "culpa sindical" y el "equilibrio fiscal":** Reducir el
