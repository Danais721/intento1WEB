import streamlit as st

# --- CONFIGURACIÓN DE LA PÁGINA (Tema Oscuro/Colorido por Defecto) ---
st.set_page_config(page_title="Teletón Conecta T", page_icon="🦾", layout="centered")

# --- ESTILOS CSS PERSONALIZADOS PARA ROMPER LO PLANO ---
st.markdown("""
    <style>
        /* Fondo general y fuentes */
        .stApp {
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        }
        
        /* Tarjetas de Contenedores */
        .card-teletin {
            background-color: white;
            padding: 20px;
            border-radius: 15px;
            border-left: 6px solid #E30613;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin-bottom: 20px;
        }
        
        /* Títulos llamativos */
        .titulo-app {
            color: #E30613;
            font-family: 'Arial Black', Gadget, sans-serif;
            text-align: center;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        
        /* Avatar Flotante */
        .avatar-container {
            text-align: center;
            background: radial-gradient(circle, #ffebeb 0%, #ffffff 70%);
            padding: 20px;
            border-radius: 50%;
            width: 180px;
            height: 180px;
            margin: 0 auto;
            border: 3px dashed #E30613;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 6px 12px rgba(0,0,0,0.15);
        }
        
        /* Estilo de racha fuego */
        .racha-fuego {
            font-size: 24px;
            font-weight: bold;
            color: #FF4B4B;
            background-color: #FFEAEA;
            padding: 10px;
            border-radius: 10px;
            text-align: center;
            border: 1px solid #FF4B4B;
        }
    </style>
""", unsafe_allow_html=True)

# --- INICIALIZACIÓN DEL ESTADO GLOBAL ---
if "autenticado" not in st.session_state:
    st.session_state.autenticado = False
if "nickname" not in st.session_state:
    st.session_state.nickname = ""
if "racha" not in st.session_state:
    st.session_state.racha = 0
if "teletines" not in st.session_state:
    st.session_state.teletines = 0
if "citas" not in st.session_state:
    st.session_state.citas = []
if "tareas" not in st.session_state:
    st.session_state.tareas = [
        {"titulo": "Escribir en mi Bitácora/Journal", "icon": "📖", "done": False},
        {"titulo": "Hacer los deberes del día", "icon": "✏️", "done": False},
        {"titulo": "Lavarme bien los dientes", "icon": "🪥", "done": False},
        {"titulo": "Tomar agua saludable", "icon": "💧", "done": False},
        {"titulo": "Alimentarme sano y fuerte", "icon": "🍎", "done": False},
        {"titulo": "Mis ejercicios diarios Teletón", "icon": "🦾", "done": False},
    ]
if "accesorio_equipado" not in st.session_state:
    st.session_state.accesorio_equipado = "Ninguno"

# ==========================================
# 🔑 PANTALLA 1: INGRESO DESDE CERO
# ==========================================
if not st.session_state.autenticado:
    st.markdown("<h1 class='titulo-app'>🦾 TELETÓN CONECTA T</h1>", unsafe_allow_html=True)
    
    # Teletín de bienvenida llamativo
    st.markdown("""
        <div class='card-teletin' style='text-align: center;'>
            <span style='font-size: 65px;'>🤖✨</span>
            <h3 style='margin: 10px 0; color: #333;'>¡Hola! Soy Teletín</h3>
            <p style='color: #666;'>¡Estoy listo para acompañarte en tu rutina! Crea tu cuenta desde cero para empezar a ganar medallas.</p>
        </div>
    """, unsafe_allow_html=True)
    
    with st.container():
        st.subheader("📝 REGISTRO DE NUEVO HÉROE")
        usuario = st.text_input("Usuario o RUT")
        nickname_input = st.text_input("¿Cómo quieres que te llame Teletín? (Apodo)", placeholder="Ej: Super Rodri / Anto")
        password = st.text_input("Contraseña Secreta", type="password")
        
        if st.button("🚀 ¡INICIAR AVENTURA DESDE CERO!", use_container_width=True):
            if usuario and nickname_input and password:
                st.session_state.nickname = nickname_input
                st.session_state.autenticado = True
                st.balloons() # Animación festiva de globos
                st.rerun()
            else:
                st.error("⚠️ Teletín necesita que completes todos los campos para registrarte.")

# ==========================================
# 🏠 SISTEMA PRINCIPAL (AUTENTICADO)
# ==========================================
else:
    # --- BARRA LATERAL ESTILIZADA ---
    st.sidebar.markdown("<h1 style='color: #E30613; text-align: center;'>🤖 CONECTA T</h1>", unsafe_allow_html=True)
    st.sidebar.markdown(f"<div style='text-align: center; padding: 10px; background-color: #fff; border-radius: 10px; border: 2px solid #E30613;'><b>Héroe activo:</b><br><span style='font-size: 18px; color:#E30613;'>✨ {st.session_state.nickname} ✨</span></div>", unsafe_allow_html=True)
    
    st.sidebar.write("")
    st.sidebar.write(f"🪙 **Teletines:** {st.session_state.teletines}")
    st.sidebar.write(f"👕 **Accesorio:** {st.session_state.accesorio_equipado}")
    
    # Racha visual en la barra lateral
    st.sidebar.markdown(f"<div class='racha-fuego'>🔥 Racha: {st.session_state.racha} Días</div>", unsafe_allow_html=True)
    
    st.sidebar.write("---")
    menu = st.sidebar.radio(
        "🔮 MENÚ DE AVENTURAS:",
        ["Inicio", "Agenda Médica", "Armario de Teletín", "Jardín Mágico", "Bitácora Emocional", "Panel de Tareas"]
    )
    
    # 📌 PANTALLA 2: DASHBOARD
    if menu == "Inicio":
        st.markdown(f"<h1 style='color: #333;'>¡Bienvenido de vuelta, {st.session_state.nickname}!</h1>", unsafe_allow_html=True)
        
        # Burbuja de diálogo de Teletín animada con HTML
        st.markdown(f"""
            <div style='display: flex; align-items: center; background-color: white; padding: 15px; border-radius: 15px; border: 2px solid #E30613; margin-bottom: 25px;'>
                <div style='font-size: 45px; margin-right: 15px;'>🤖💬</div>
                <div style='color: #333; font-weight: bold;'>
                    ¡Hola! Hoy es un gran día para entrenar tu autonomía. ¡Completa tus tareas para conseguir Teletines y vestir al maniquí!
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
                <div style='background-color: #FFF3CD; padding: 20px; border-radius: 15px; text-align: center; border: 1px solid #FFE69C;'>
                    <span style='font-size: 40px;'>🔥</span>
                    <h3 style='margin:0; color: #856404;'>Racha Actual</h3>
                    <h1 style='margin:0; color: #856404;'>{st.session_state.racha} Días</h1>
                </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
                <div style='background-color: #D1ECF1; padding: 20px; border-radius: 15px; text-align: center; border: 1px solid #BEE5EB;'>
                    <span style='font-size: 40px;'>🪙</span>
                    <h3 style='margin:0; color: #0C5460;'>Mis Monedas</h3>
                    <h1 style='margin:0; color: #0C5460;'>{st.session_state.teletines}</h1>
                </div>
            """, unsafe_allow_html=True)

    # 📅 PANTALLA 3: AGENDA MÉDICA
    elif menu == "Agenda Médica":
        st.title("📅 Mi Agenda Médica")
        
        with st.form("nueva_cita"):
            st.markdown("##### 🩺 Agregar Nueva Cita Desde Cero")
            doc = st.text_input("Nombre del Profesional", placeholder="Ej: Dr. Francisco Rojas")
            especialidad = st.selectbox("Especialidad", ["Kinesiólogo (Kine)", "Terapeuta Ocu. (Teo)", "Fonoaudiólogo", "Psicólogo", "Fisiatra"])
            fecha_hora = st.text_input("Fecha y Hora", placeholder="Ej: Jueves 14 - 11:30 AM")
            color_cita = st.selectbox("Color distintivo para el borde:", ["Rojo Teletón", "Morado Mágico", "Azul Eléctrico", "Verde Esperanza"])
            
            if st.form_submit_button("🎨 Guardar Cita Personalizada"):
                if doc and fecha_hora:
                    color_map = {"Rojo Teletón": "#E30613", "Morado Mágico": "#9B5DE5", "Azul Eléctrico": "#00BBF9", "Verde Esperanza": "#00F5D4"}
                    st.session_state.citas.append({
                        "doc": f"{doc} ({especialidad})",
                        "fecha": fecha_hora,
                        "color": color_map[color_cita]
                    })
                    st.success("¡Cita agendada visualmente!")
                    st.rerun()
                else:
                    st.error("Faltan datos para crear la tarjeta de cita.")
                    
        st.write("---")
        st.subheader("📆 Tus Próximas Citas Médicas")
        if not st.session_state.citas:
            st.info("No tienes citas agregadas. Tu calendario está limpio.")
        else:
            for cita in st.session_state.citas:
                st.markdown(f"""
                    <div style='border-left: 8px solid {cita['color']}; background-color: white; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); margin-bottom: 12px;'>
                        <h4 style='margin:0; color:#333;'>🩺 {cita['doc']}</h4>
                        <span style='color: #666; font-size: 14px;'><b>Horario:</b> {cita['fecha']}</span>
                    </div>
                """, unsafe_allow_html=True)

    # 👕 PANTALLA 4: ARMARIO DE TELETÍN
    elif menu == "Armario de Teletín":
        st.title("👕 El Armario Interactivo")
        
        col_avatar, col_tienda = st.columns([1, 1])
        
        with col_avatar:
            # Aquí aplicamos el CSS del avatar circular dinámico
            avatar_emojis = {"Ninguno": "🤖", "Peluca Afro 🦱": "🦱🤖", "Casco Héroe 🪖": "🪖🤖", "Lentes Pro 🕶️": "🕶️🤖"}
            emoji_render = avatar_emojis.get(st.session_state.accesorio_equipado, "🤖")
            
            st.markdown(f"""
                <div class='avatar-container'>
                    <span style='font-size: 70px;'>{emoji_render}</span>
                </div>
                <p style='text-align: center; margin-top: 15px; font-weight: bold; color: #333;'>
                    Outfit equipado: <br><span style='color:#E30613;'>{st.session_state.accesorio_equipado}</span>
                </p>
            """, unsafe_allow_html=True)
            
        with col_tienda:
            st.markdown(f"<h5>🛒 Tienda (Tienes: 🪙 {st.session_state.teletines})</h5>", unsafe_allow_html=True)
            items = [
                {"nombre": "Peluca Afro 🦱", "precio": 40, "desc": "Estilo retro divertido"},
                {"nombre": "Casco Héroe 🪖", "precio": 60, "desc": "Para misiones de kine"},
                {"nombre": "Lentes Pro 🕶️", "precio": 30, "desc": "Modo súper autónomo"},
            ]
            
            for item in items:
                with st.expander(f"{item['nombre']} — 🪙 {item['precio']}"):
                    st.write(item['desc'])
                    if st.button("Equipar / Comprar", key=item['nombre']):
                        if st.session_state.teletines >= item['precio'] or st.session_state.accesorio_equipado == item['nombre']:
                            if st.session_state.accesorio_equipado != item['nombre']:
                                st.session_state.teletines -= item['precio']
                            st.session_state.accesorio_equipado = item['nombre']
                            st.rerun()
                        else:
                            st.error("¡Necesitas más Teletines! Completa tareas en el panel.")

    # 🌱 PANTALLA 5: JARDÍN MÁGICO
    elif menu == "Jardín Mágico":
        st.title("🌱 El Jardín de la Racha Mágica")
        
        # Evolución visual del árbol
        if st.session_state.racha == 0:
            fase, icono, bg, texto_fase = "Semilla Inicial", "🌱", "#FCEADE", "¡Tu maceta está vacía! Completa tus tareas de hoy para sembrar la primera semilla mágica."
        elif 1 <= st.session_state.racha < 5:
            fase, icono, bg, texto_fase = "Brote Fuerte", "🌿", "#E8F5E9", "¡Excelente! Tu constancia está haciendo que el brote de autonomía empiece a crecer."
        else:
            fase, icono, bg, texto_fase = "Árbol Supremo de Frutos", "🌳🍎✨", "#C8E6C9", "¡Increíble! Has creado un árbol gigante que da frutos sanos por tus hábitos."
            
        st.markdown(f"""
            <div style='background-color: {bg}; padding: 35px; border-radius: 20px; border: 3px dashed #333; text-align: center; box-shadow: inset 0 0 10px rgba(0,0,0,0.05);'>
                <span style='font-size: 100px;'>{icono}</span>
                <h2 style='color: #2E7D32; margin-top: 10px; font-family:Impact;'>{fase}</h2>
                <p style='color: #444; font-size: 16px; padding: 0 20px;'>{texto_fase}</p>
                <div style='display: inline-block; background-color: white; padding: 5px 15px; border-radius: 20px; font-weight: bold; border: 1px solid #333;'>
                    💧 {st.session_state.racha} Días Regados
                </div>
            </div>
        """, unsafe_allow_html=True)

    # 📖 PANTALLA 6: BITÁCORA EMOCIONAL
    elif menu == "Bitácora Emocional":
        st.title("📖 Mi Bitácora de Autocuidado")
        
        st.markdown("<div class='card-teletin'><b>Escribe en tu diario seguro.</b> Teletín leerá tus sentimientos y te dará un súper consejo motivador personalizado.</div>", unsafe_allow_html=True)
        
        emocion = st.select_slider("¿Cómo sientes tu cuerpo y mente hoy?", options=["FRUSTRADO", "CANSADO", "NEUTRO", "CON ENERGÍA", "FELIZ"])
        nota = st.text_area("Cuéntame qué hiciste hoy o qué ejercicio te costó un poco más:")
        
        if st.button("🔒 Guardar en mi Diario Secreto"):
            st.session_state.journal_guardado = True
            
        if "journal_guardado" in st.session_state:
            st.write("---")
            if emocion in ["CANSADO", "FRUSTRADO"]:
                st.markdown(f"""
                    <div style='background-color: #FFF3CD; padding: 15px; border-radius: 12px; border-left: 5px solid #FFC107;'>
                        <h5 style='color: #856404; margin:0;'>🤖 TELETÍN COMPAÑERO DICE:</h5>
                        <p style='margin:5px 0 0 0; color:#856404;'>¡Oye, {st.session_state.nickname}! Está bien sentirse cansado. Tu cuerpo se esfuerza al máximo y eso te hace un valiente. ¡Descansa hoy, que recuperar fuerzas es parte de ganar la meta! 💕</p>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div style='background-color: #D4EDDA; padding: 15px; border-radius: 12px; border-left: 5px solid #28A745;'>
                        <h5 style='color: #155724; margin:0;'>🤖 TELETÍN CELEBRA CONTIGO:</h5>
                        <p style='margin:5px 0 0 0; color:#155724;'>¡Qué increíble, {st.session_state.nickname}! Me contagias toda tu energía positiva. ¡Ver tus logros de autonomía me demuestra que eres un campeón imparable! ✨</p>
                    </div>
                """, unsafe_allow_html=True)

    # 📝 PANTALLA 7: PANEL DE TAREAS
    elif menu == "Panel de Tareas":
        st.title("📝 Mis Metas de Autonomía")
        st.write("Marca las actividades que lograste completar de manera independiente hoy:")
        
        completadas = 0
        for i, tarea in enumerate(st.session_state.tareas):
            st.session_state.tareas[i]["done"] = st.checkbox(f"{tarea['icon']} {tarea['titulo']}", value=tarea['done'], key=f"t_{i}")
            if st.session_state.tareas[i]["done"]:
                completadas += 1
                
        progreso = completadas / len(st.session_state.tareas)
        
        # Barra de progreso de color rojo llamativo
        st.write(f"**Nivel de Logro Diario:** {int(progreso * 100)}%")
        st.progress(progreso)
        
        st.write("---")
        if st.button("🏁 Guardar Progreso y Cerrar el Día", use_container_width=True):
            if progreso == 1.0:
                st.session_state.racha += 1
                st.session_state.teletines += 50
                st.success("🎉 ¡Día Perfecto! +1 Día de racha al jardín y ganas 🪙 50 Teletines.")
            elif progreso >= 0.5:
                st.session_state.racha += 1
                st.session_state.teletines += 20
                st.success("👍 ¡Buen avance! Mantienes tu racha activa y ganas 🪙 20 Teletines.")
            else:
                st.session_state.racha = 0
                st.warning("Completaste menos de la mitad de tus tareas. La racha vuelve a 0. ¡Mañana te recuperarás!")
            
            # Resetear para simular el siguiente día
            for t in st.session_state.tareas:
                t["done"] = False
            st.rerun()