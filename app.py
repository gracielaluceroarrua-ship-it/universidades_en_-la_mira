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
    st.subheader("¿Qué está pasando en las universidades nacionales?")
    
    st.write(
        "Te preparaste durante semanas, asististe a consultas, completaste trabajos prácticos, repasaste todo. "
        "Ya rendiste y faltan unos minutos para pasar a la instancia oral o esperar que corrijan tu examen. "
        "Aprovechá este rato para pensar sobre lo que circula en redes y pasillos acerca del conflicto universitario "
        "con datos y reflexiones."
    )
    
    st.info("⏱️ Duración estimada: 4 a 5 minutos. Elegí tu propio camino.")
    
    if st.button("🚪 Entrar al pasillo", type="primary"):
        ir_a("pregunta_inicial")

# ---------------------------------------------------------
# 1. PUERTA DISPARADORA: ¿SÍ O NO?
# ---------------------------------------------------------
elif st.session_state.paso == "pregunta_inicial":
    st.progress(15, text="Paso 1 de 6: Antes de empezar")
    st.header("Antes de empezar, queremos compartirles algo importante.")
    st.write(
        "Hoy estamos acá, rindiendo este examen en el contexto de un paro universitario en respuesta "
        "a la indiferencia del gobierno nacional frente al cumplimiento de la Ley de Financiamiento Universitario. "
        "Nosotras decidimos tomar el examen a pesar de eso, pero interrumpir esta instancia "
        "(aunque sea brevemente) porque no podemos quedarnos calladas."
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
    * **Sobre la "culpa sindical" y el "equilibrio fiscal":** Reducir el reclamo a un capricho gremial ignora el malestar de docentes y nodocentes de base (muchos no afiliados o que debaten internamente), la caída salarial superior al 34% entre noviembre de 2023 y 2026 (según CEPA) y el incumplimiento de una ley sancionada por el Congreso. Y el argumento de que todo aumento rompe el equilibrio fiscal omite que el costo de la Ley 27.795 era de apenas **0,14% a 0,23% del PBI**.
    """)
    if st.button("Ver datos de salarios y avanzar ➡️", type="primary"):
        ir_a("datos_salarios")

# ---------------------------------------------------------
# RAMA B: PARA QUIENES RESPONDEN "NO"
# ---------------------------------------------------------
elif st.session_state.paso == "rama_b_1":
    st.progress(30, text="Paso 2 de 6: Reconstruyendo el conflicto")
    st.header("Rama B: Qué pasó mientras estabas estudiando")
    st.write(
        "No sabías que había paro, pero al llegar te encontrás con que hoy no se toma tu mesa o que "
        "el equipo docente abre la instancia recordando el contexto de paro y desfinanciamiento. "
        "**¿Qué te gustaría entender primero?**"
    )
    
    if st.button("B1. Por qué sigue el conflicto si los rectores ya negociaron un acuerdo por $9,7 billones."):
        ir_a("rama_b_1_b1")
    if st.button("B2. Qué tiene que ver el salario del personal con la calidad de mi formación y las prestaciones de la facultad."):
        ir_a("datos_salarios")
    if st.button("B3. Qué hay de cierto en que 'no hay plata' y que 'las universidades no se dejan auditar'."):
        ir_a("bloque_auditorias")

elif st.session_state.paso == "rama_b_1_b1":
    st.progress(45, text="Paso 3 de 6: El acuerdo de los rectores")
    st.info("📄 Lo que dice y lo que deja afuera el acuerdo")
    st.write(
        "El Consejo Interuniversitario Nacional (CIN) anunció un entendimiento con sectores del Senado por unos "
        "**$9,7 billones** para 2027 (presupuesto directo y prórroga de exenciones de aportes patronales), "
        "pero **no resuelve el conflicto**:"
    )
    st.markdown("""
    * Queda por debajo de los **$10 a $11 billones** calculados como piso necesario para cumplir la Ley de Financiamiento.
    * Proyecta una recomposición desde enero de 2027 (alrededor del 31%-34% hacia adelante), pero **no compensa los ~12 sueldos perdidos** entre 2024 y 2026.
    * **Deja afuera el aumento de becas estudiantiles** y no revierte el desplome de **Ciencia y Tecnología** (que bajó al **0,18% del PBI** frente al **0,30% de 2023**).
    * Depende de su sanción definitiva y de que el Ejecutivo no vete puntos clave.
    """)
    if st.button("Continuar: Salarios, prestaciones y calidad educativa ➡️", type="primary"):
        ir_a("datos_salarios")

# ---------------------------------------------------------
# BLOQUE DE SALARIOS Y CALIDAD EDUCATIVA
# ---------------------------------------------------------
elif st.session_state.paso == "datos_salarios":
    st.progress(65, text="Paso 4 de 6: Salarios, prestaciones y calidad")
    st.header("🎓 ¿Por qué la calidad educativa está atada a los salarios y al presupuesto?")
    st.write(
        "Gremios docentes y nodocentes como **CONADU, FEDUN y FATUN**, junto con informes técnicos como los "
        "del **CEPA**, vienen advirtiendo sobre el deterioro del sistema universitario:"
    )
    st.markdown("""
    * **Caída del salario real y pobreza:** Entre noviembre de 2023 y 2026 el salario real cayó más de un **34%**. Gran parte de los cargos docentes (especialmente auxiliares y dedicaciones simples o semi-exclusivas) y del personal nodocente perciben haberes por debajo de la línea de pobreza e incluso de indigencia.
    * **Dedicación simple y pluriempleo:** Cerca del **70%** de los docentes tienen **dedicación simple** (10 horas semanales), con básicos que rondaron los **$200.000 a $300.000** mensuales en 2026; incluso cargos semi-exclusivos perdieron alrededor de la mitad de su poder adquisitivo en la última década. Muchos docentes ponen plata de su bolsillo para viajar a tomar examen o sostener cursadas y deben buscar dos o tres trabajos afuera.
    * **Impacto en la calidad y la vida cotidiana:** Menos horas de consulta, menos actualización de programas, menos dirección de tesis, fuga de docentes e investigadores hacia el sector privado o el exterior, y afectación de los equipos nodocentes que sostienen el **SIU Guaraní**, bibliotecas, laboratorios y títulos. A eso se suma el impacto en **becas, comedor, mantenimiento edilicio, comodidades y compra de insumos**.
    """)
    if st.button("Ir al bloque clave sobre Auditorías y desinformación ➡️", type="primary"):
        ir_a("bloque_auditorias")

# ---------------------------------------------------------
# BLOQUE TRANSVERSAL: AUDITORÍAS Y DESINFORMACIÓN
# ---------------------------------------------------------
elif st.session_state.paso == "bloque_auditorias":
    st.progress(80, text="Paso 5 de 6: Auditorías y desinformación")
    st.header("🔍 El dato clave: Auditorías, AGN y redes sociales")
    
    st.markdown("""
    <div class="destacado">
    <strong>Ahí donde reina el desconocimiento, reinan también la desinformación y la manipulación.</strong>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    1. **La auditoría está fijada por ley:** El control externo de las universidades nacionales está establecido por ley.
    2. **La realiza la AGN (un organismo del Estado):** Es la **Auditoría General de la Nación** —organismo estatal de control externo que asiste al Congreso— quien realiza auditorías y publica informes (por ejemplo, sobre la UBA y la UNC, además de rendiciones mensuales ante la Subsecretaría de Políticas Universitarias).
    3. **La contradicción del discurso oficial:** Repetir que las universidades "no se dejan auditar" carece de sustento y es contradictorio para el propio Gobierno, que intenta desviar la atención —discutiendo la intervención de la **SIGEN**, dependiente del Ejecutivo, frente a la autonomía universitaria constitucional— aprovechando el desconocimiento general sobre cómo funcionan estos controles.
    """)
    
    st.markdown("""
    <div class="reflexion">
    <strong>Cuidado con los recortes en redes:</strong> Muchas publicaciones en redes no solo difunden información recortada o falsa, sino que alimentan reacciones rápidas por encima del debate y la reflexión, herramientas claves para entender lo que pasa.
    </div>
    """, unsafe_allow_html=True)
    
    with st.expander("📚 Ver fuentes y marco normativo para chequear"):
        st.markdown("""
        * **Constitución Nacional (Art. 75, inc. 19):** Autonomía y autarquía universitaria.
        * **Ley 24.156 (Arts. 116-118) y Ley 24.521 (Art. 59 bis):** Control externo a cargo de la **AGN**.
        * **Informes públicos de la AGN (`agn.gob.ar`)** y análisis de la **OPC** y **CEPA**.
        * **Ley 27.795 de Financiamiento Universitario:** Sancionada, vetada, insistida por el Congreso en 2025 y luego suspendida por decreto presidencial.
        """)
    
    if st.button("Avanzar al cierre: ¿Por qué involucrarse? ➡️", type="primary"):
        ir_a("cierre_participacion")

# ---------------------------------------------------------
# 6. CIERRE: POR QUÉ INVOLUCRARSE COMO ESTUDIANTE
# ---------------------------------------------------------
elif st.session_state.paso == "cierre_participacion":
    st.progress(100, text="Paso 6 de 6: La salida al patio")
    st.header("🎓 La puerta se abre: ¿Por qué es fundamental que te involucres?")
    
    st.markdown("""
    * **No es política partidaria, es un derecho y un bien común:** Defender la universidad pública y su presupuesto no es hacer política partidaria: es hablar de cómo decidimos vivir juntos, qué sostenemos y qué dice nuestra ley (que reconoce la educación superior como un **derecho humano universal** que el Estado debe garantizar).
    * **A la universidad pública la pagamos entre todos:** Es un bien común y un derecho del pueblo que se cuida, se aporta y se defiende. La deuda con la educación que recibimos se honra defendiendo que otros también puedan acceder a ella.
    * **Quién es el responsable y por qué callar no es neutral:** No son los trabajadores de la universidad quienes atentan contra los derechos de los estudiantes cuando hacen paro o hablan de las condiciones que afectan el funcionamiento universitario, sino el **Estado** (a través del gobierno de turno) quien debe garantizar un sistema sustentable y de calidad. Callar o hacer como si nada ocurriera no es neutral: es elegir qué se dice y qué se calla.
    * **Tu rol como estudiante:** Informarte en fuentes confiables, frenar información recortada o falsa en redes y grupos, debatir con respeto y participar en asambleas, clases públicas o espacios de tu facultad. (Como ocurrió cuando el decano de FAMAF-UNC defendió la postura de las universidades en un acto de colación, o cuando un equipo docente abre una mesa de examen compartiendo estas palabras antes de empezar).
    """)
    
    st.divider()
    st.subheader("Antes de irte, elegí tu próximo paso:")
    accion = st.radio(
        "¿Qué te llevás de este recorrido?",
        [
            "Compartir datos verificados y reflexiones en los grupos de mi cursada para evitar recortes o noticias falsas.",
            "Participar en asambleas, clases públicas o debates de mi facultad sobre becas, presupuesto y cursada.",
            "Revisar las fuentes normativas y presupuestarias (Ley 27.795, informes de la AGN, presupuesto universitario)."
        ]
    )
    
    if st.button("✅ Confirmar y finalizar recorrido", type="primary"):
        st.balloons()
        st.success(f"¡Gracias por participar! Elegiste: *{accion}*")
        
    st.write("")
    if st.button("🔄 Volver a empezar el juego"):
        st.session_state.mitos_vistos = []
        ir_a("portada")
