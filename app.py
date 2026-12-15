import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Claves para pensar el conflicto de las universidades nacionales",
    page_icon="🎓",
    layout="centered"
)

# Inicialización del estado de navegación
if "paso" not in st.session_state:
    st.session_state.paso = "portada"
if "rama" not in st.session_state:
    st.session_state.rama = None
if "auditoria_vista" not in st.session_state:
    st.session_state.auditoria_vista = False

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
    </style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 0. PORTADA GANCHO
# ---------------------------------------------------------
if st.session_state.paso == "portada":
    st.title("🎓 Mientras esperás tu nota...")
    st.subheader("¿Cuánto sabés de lo que está pasando en las universidades nacionales?")
    
    st.write(
        "Venís preparando la materia hace semanas, repasaste todo, asististe a consulta, completaste trabajos prácticos. Ya rendiste el escrito y te faltan unos minutos para pasar al examen oral. O tal vez sólo estás esperando tu nota."
        "Pone a prueba lo que creés saber sobre lo que está pasando hoy en tu universidad."
    )
    
    st.info("⏱️ Duración estimada: 3 a 4 minutos. Elegí tu propio camino.")
    
    if st.button("🚪 Entrar al desafío", type="primary"):
        ir_a("pregunta_inicial")

# ---------------------------------------------------------
# 1. PUERTA DISPARADORA: ¿SÍ O NO?
# ---------------------------------------------------------
elif st.session_state.paso == "pregunta_inicial":
    st.progress(15, text="Paso 1 de 5: La puerta del aula")
    st.header("Llegás al aula, pero la puerta está cerrada...")
    st.write(
        "En la cartelera hay un aviso de suspensión de actividades y varios estudiantes "
        "conversando en el pasillo. Antes de acercarte a leer, respondé con sinceridad:"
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
    st.progress(35, text="Paso 2 de 5: Poner a prueba lo que sabés")
    st.header("Rama A: Contrastando lo que escuchaste")
    st.write(
        "Si ya sabías del paro, seguramente leíste titulares o escuchaste opiniones en redes. "
        "**¿Cuál de estas frases creés que explica mejor lo que está pasando?**"
    )
    
    if st.button("A1. 'Es un reclamo salarial, pero los rectores ya cerraron un acuerdo con el Gobierno, así que ya está resuelto.'"):
        ir_a("rama_a_1_feedback_a1")
    if st.button("A2. 'Es un conflicto de fondo: el ajuste afecta salarios, becas, ciencia y la calidad de lo que estudiamos.'"):
        ir_a("rama_a_1_feedback_a2")
    if st.button("A3. 'Paran en diciembre para presionar, pero el presupuesto subió más que la inflación y no se dejan auditar.'"):
        ir_a("rama_a_1_feedback_a3")

elif st.session_state.paso == "rama_a_1_feedback_a1":
    st.progress(50, text="Paso 3 de 5: Revisando la letra chica")
    st.warning("🔍 ¡Frená y revisá la letra chica del acuerdo!")
    st.write(
        "Es cierto que el Consejo Interuniversitario Nacional (CIN) anunció un entendimiento con sectores "
        "del Senado por unos **$9,7 billones** para 2027. Pero **ese acuerdo no resuelve el conflicto** por tres razones:"
    )
    st.markdown("""
    1. **No devuelve lo perdido:** Proyecta una actualización hacia adelante (desde enero de 2027), pero no compensa los **aproximadamente 12 sueldos perdidos** por la caída salarial acumulada entre 2024 y 2026.
    2. **Deja afuera pilares clave:** No incluye aumentos para **becas estudiantiles** ni revierte el desplome de la inversión en **Ciencia y Tecnología** (que cayó al 0,18% del PBI).
    3. **Incertidumbre política:** Depende de la sanción definitiva en el Congreso sin cambios y bajo la advertencia previa del Ejecutivo de vetar artículos que alteren su esquema fiscal.
    """)
    if st.button("Continuar al siguiente paso ➡️", type="primary"):
        ir_a("rama_a_2")

elif st.session_state.paso == "rama_a_1_feedback_a2":
    st.progress(50, text="Paso 3 de 5: Diagnóstico acertado")
    st.success("🎯 ¡Vas por buen camino!")
    st.write(
        "Identificaste el núcleo del problema: el conflicto no se reduce a un solo sector ni a una sola fecha. "
        "Mientras los gastos operativos mínimos impiden el cierre físico de los edificios, el corazón académico "
        "—salarios docentes y nodocentes, becas estudiantiles e investigación— atraviesa un deterioro profundo."
    )
    if st.button("Continuar al siguiente paso ➡️", type="primary"):
        ir_a("rama_a_2")

elif st.session_state.paso == "rama_a_1_feedback_a3":
    st.progress(50, text="Paso 3 de 5: Alerta de desinformación")
    st.error("⚠️ ¡Alerta de dato engañoso!")
    st.write("Esa frase combina dos afirmaciones muy repetidas que se desarman al revisar los datos y la ley:")
    
    st.markdown("""
    * **Sobre el presupuesto:** Aunque los montos en pesos subieron en términos nominales por la inflación acumulada, en **poder de compra real** el presupuesto cayó más de un 30% respecto de 2023. Aplicar la Ley 27.795 de Financiamiento Universitario representaba apenas entre el **0,14% y el 0,23% del PBI**.
    * **Sobre las auditorías:** Las universidades son auditadas por ley por la **Auditoría General de la Nación (AGN)**, un organismo del propio Estado.
    """)
    if st.button("Profundizar en el tema auditorías y avanzar ➡️", type="primary"):
        ir_a("bloque_auditorias")

elif st.session_state.paso == "rama_a_2":
    st.progress(65, text="Paso 3 de 5: ¿Por qué en diciembre?")
    st.header("La pregunta del pasillo: ¿Por qué en diciembre?")
    st.write(
        "Un compañero se acerca molesto con su libreta: *'Todo bien con el reclamo, pero ¿por qué suspenden "
        "mesas justo en diciembre cuando venimos a rendir finales?'*"
    )
    st.write("**¿Qué le respondés?**")
    
    if st.button("1. 'Porque en diciembre ya terminó el cursado: es la instancia donde se visibiliza que el sistema venía sosteniéndose con sueldos bajo la línea de pobreza y tras incumplirse la Ley de Financiamiento.'"):
        ir_a("rama_a_2_ok")
    if st.button("2. 'Porque los docentes quieren perjudicar directamente a los estudiantes para negociar.'"):
        ir_a("rama_a_2_contraste")

elif st.session_state.paso == "rama_a_2_ok":
    st.success("✅ Exacto.")
    st.write(
        "Durante todo el año, miles de docentes sostuvieron el cursado cobrando salarios por debajo de la línea "
        "de pobreza (cerca del 70% tiene dedicación simple, con básicos que rondaron los $200.000-$300.000 en 2026) "
        "o pagando transporte y materiales de su bolsillo. Tras el veto y la suspensión por decreto de la **Ley 27.795**, "
        "la medida en diciembre visibiliza que **sin condiciones salariales dignas no se puede sostener la evaluación ni la calidad académica**."
    )
    if st.button("Ir al bloque clave sobre Auditorías ➡️", type="primary"):
        ir_a("bloque_auditorias")

elif st.session_state.paso == "rama_a_2_contraste":
    st.warning("🔄 Mirémoslo desde otro ángulo:")
    st.write(
        "Aunque la suspensión de una mesa genera incertidumbre en la planificación estudiantil, reducir el conflicto "
        "a 'querer perjudicar alumnos' oculta la causa real: los docentes perdieron más de un 34% de su poder adquisitivo "
        "y el Ejecutivo suspendió la Ley 27.795 aprobada por el Congreso. Además, en diciembre ya no hay clases regulares para parar "
        "y cada cátedra y facultad debate cómo implementar la medida cuidando las trayectorias estudiantiles."
    )
    if st.button("Ir al bloque clave sobre Auditorías ➡️", type="primary"):
        ir_a("bloque_auditorias")

# ---------------------------------------------------------
# RAMA B: PARA QUIENES RESPONDEN "NO"
# ---------------------------------------------------------
elif st.session_state.paso == "rama_b_1":
    st.progress(35, text="Paso 2 de 5: Reconstruyendo el conflicto")
    st.header("Rama B: Qué pasó mientras estabas estudiando")
    st.write(
        "No sabías que había paro, pero al llegar te encontrás con que hoy no se toma tu mesa de final. "
        "En el pasillo escuchás tres comentarios distintos. **¿Cuál te genera más dudas?**"
    )
    
    if st.button("B1. 'Me sorprende que paren si hace poco salió que los rectores cerraron un acuerdo millonario con el Gobierno.'"):
        ir_a("rama_b_1_b1")
    if st.button("B2. 'No entiendo qué tiene que ver el sueldo de un profesor o un administrativo con la calidad de mi título.'"):
        ir_a("rama_b_1_b2")
    if st.button("B3. 'Escuché que no hay plata y que las universidades no se dejan auditar, entonces no sé quién tiene razón.'"):
        ir_a("rama_b_1_b3")

elif st.session_state.paso == "rama_b_1_b1":
    st.progress(55, text="Paso 3 de 5: El acuerdo de los rectores")
    st.info("📄 Lo que dice y lo que omite el acuerdo")
    st.write(
        "Es verdad que los rectores (CIN) negociaron un esquema de **$9,7 billones** para 2027. "
        "Pero ese entendimiento cubre gastos básicos operativos y proyecta una actualización salarial recién "
        "desde enero de 2027:"
    )
    st.markdown("""
    * **No compensa los ~12 sueldos perdidos** entre 2024 y 2026.
    * **Deja afuera el aumento de becas estudiantiles** (indispensables para que muchos compañeros no abandonen).
    * **No revierte el recorte en Ciencia y Tecnología** (que cayó al 0,18% del PBI).
    """)
    if st.button("Continuar: ¿Cómo afecta esto a la calidad educativa? ➡️", type="primary"):
        ir_a("rama_b_1_b2")

elif st.session_state.paso == "rama_b_1_b2":
    st.progress(65, text="Paso 3 de 5: Salarios y calidad educativa")
    st.info("🎓 ¿Por qué tu título depende de los salarios universitarios?")
    st.write(
        "Una universidad no son solo paredes con luz: es una comunidad que investiga, prepara clases, corrige y gestiona."
    )
    st.markdown("""
    * **Pluriempleo y fuga de cerebros:** Cuando el 70% de los docentes tiene cargos simples con básicos por debajo de la línea de pobreza (tras una caída salarial superior al 34%), debe buscar dos o tres trabajos afuera. Eso significa **menos horas de consulta, menos actualización de programas, menos dirección de tesis** y el abandono de docentes e investigadores hacia el sector privado o el exterior.
    * **El rol nodocente:** Sin personal administrativo, técnico y de mantenimiento bien pago, fallan el **SIU Guaraní**, las bibliotecas, los laboratorios y la emisión de títulos.
    """)
    if st.button("Continuar al bloque clave sobre Auditorías ➡️", type="primary"):
        ir_a("bloque_auditorias")

elif st.session_state.paso == "rama_b_1_b3":
    st.progress(65, text="Paso 3 de 5: El mito del gasto y el control")
    st.warning("⚖️ Vamos a los datos verificables:")
    st.markdown("""
    * **Sobre el costo fiscal:** Aplicar la Ley 27.795 de Financiamiento Universitario (sancionada por el Congreso y suspendida por decreto) costaba apenas entre el **0,14% y el 0,23% del PBI**.
    * **Sobre el presupuesto real:** Aunque en pesos nominales haya más billetes por la inflación, en **términos reales** (poder de compra) el presupuesto cayó más del 30% desde 2023.
    """)
    if st.button("Revisar qué pasa realmente con las Auditorías ➡️", type="primary"):
        ir_a("bloque_auditorias")

# ---------------------------------------------------------
# BLOQUE TRANSVERSAL OBLIGATORIO: AUDITORÍAS Y DESINFORMACIÓN
# ---------------------------------------------------------
elif st.session_state.paso == "bloque_auditorias":
    st.progress(80, text="Paso 4 de 5: Desarmando la desinformación")
    st.header("🔍 El dato clave: ¿Es verdad que las universidades no se dejan auditar?")
    
    st.markdown("""
    <div class="destacado">
    <strong>Ahí donde reina el desconocimiento, reinan también la desinformación y la manipulación.</strong>
    </div>
    """, unsafe_allow_html=True)
    
    st.write(
        "Uno de los argumentos más repetidos para justificar el desfinanciamiento es que las universidades "
        "'son una caja negra' o 'no se dejan auditar'. Veamos por qué esa afirmación **carece de sustento** "
        "y encierra una **contradicción para el propio Gobierno**:"
    )
    
    st.markdown("""
    1. **La auditoría está fijada por ley:** El control externo de las universidades nacionales está establecido por la Ley de Administración Financiera y la Ley de Educación Superior.
    2. **La realiza la AGN (un organismo del Estado):** Es la **Auditoría General de la Nación** —organismo estatal de control externo que depende del Congreso— quien audita las cuentas universitarias y publica sus informes. Además, las universidades rinden cuentas mensualmente ante la Subsecretaría de Políticas Universitarias.
    3. **La contradicción oficial:** Repetir que 'no se dejan auditar' ignora que el propio Estado ya cuenta con su órgano legal de control. El Gobierno intentó desplazar la discusión hacia la intervención de la **SIGEN** (un organismo que depende directamente del Poder Ejecutivo, lo que choca con la autonomía universitaria constitucional) para **desviar la atención** del recorte salarial y presupuestario, aprovechando el desconocimiento general sobre cómo funcionan los organismos de control.
    """)
    
    with st.expander("📚 Ver fuentes y marco normativo para chequear"):
        st.markdown("""
        * **Constitución Nacional (Art. 75, inc. 19):** Garantiza la autonomía y autarquía de las universidades nacionales.
        * **Ley 24.156 (Art. 116-118) y Ley 24.521 (Art. 59 bis):** Establecen el control externo a cargo de la Auditoría General de la Nación (AGN).
        * **Informes públicos de la AGN (agn.gob.ar):** Auditorías realizadas y publicadas sobre universidades nacionales (UBA, UNC, UNLP, entre otras).
        * **Ley 27.795 de Financiamiento Universitario:** Sancionada por el Congreso, vetada, insistida y luego suspendida en su aplicación por decreto del Poder Ejecutivo.
        """)
    
    if st.button("Avanzar a la última puerta: Tu rol como estudiante ➡️", type="primary"):
        ir_a("cierre_participacion")

# ---------------------------------------------------------
# 5. CIERRE: POR QUÉ INVOLUCRARSE COMO ESTUDIANTE
# ---------------------------------------------------------
elif st.session_state.paso == "cierre_participacion":
    st.progress(100, text="Paso 5 de 5: La salida al patio")
    st.header("🎓 La puerta se abre: ¿Por qué es fundamental que te involucres?")
    
    st.write(
        "Ya sabés por qué en diciembre no hay mesas, por qué el acuerdo de los rectores no resuelve el problema, "
        "por qué el salario define la calidad de tu formación y cómo se usa la desinformación sobre las auditorías "
        "para desviar el debate."
    )
    
    st.subheader("¿Por qué este conflicto también es tuyo?")
    st.markdown("""
    * **La universidad pública gratuita y de calidad no es un fenómeno natural:** es una conquista histórica que solo se sostiene si quienes la habitan la defienden.
    * **Vos sos el sujeto de derecho:** Cuando el debate se reduce a 'el Gobierno contra los gremios', se invisibiliza que lo que está en juego es el valor de tu futuro título, el acceso a becas para que tus compañeros no abandonen y el desarrollo científico del país.
    * **Involucrarse no exige pertenecer a un partido:** Significa **informarse con fuentes confiables, frenar las noticias falsas en los grupos de cursada, participar en asambleas o clases públicas y exigir tanto al Gobierno como a las autoridades universitarias condiciones dignas para estudiar y enseñar**.
    """)
    
    st.divider()
    st.subheader("Antes de irte, elegí tu compromiso en el pasillo:")
    accion = st.radio(
        "¿Qué vas a hacer con esta información?",
        [
            "Compartir este recorrido y los datos verificados en el grupo de WhatsApp de mi materia.",
            "Acercarme a la próxima asamblea o clase pública de mi facultad para escuchar y debatir.",
            "Investigar los informes de la AGN y el presupuesto de mi propia universidad."
        ]
    )
    
    if st.button("✅ Confirmar y finalizar recorrido", type="primary"):
        st.balloons()
        st.success(f"¡Excelente elección! Tu paso elegido: *{accion}*")
        st.write("Gracias por tomarte estos minutos en el pasillo para pensar críticamente la universidad pública.")
        
    st.write("")
    if st.button("🔄 Volver a empezar el juego"):
        ir_a("portada")
