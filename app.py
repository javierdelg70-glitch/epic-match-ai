import streamlit as st
import time
import random

# 1. Configuración visual de la App
st.set_page_config(page_title="EPIC Match AI", page_icon="🎯")

st.title("🎯 EPIC Match AI")
st.markdown("**Community Multiplier Track** | Emparejamiento inteligente de Mentores y Fundadores del EPIC Lab.")
st.divider()

# 2. Base de datos (Simulada) de Mentores del Ecosistema
mentors = [
    {
        "name": "Ana Silva", 
        "sector": "Fintech & SaaS", 
        "keywords": ["capital", "inversion", "b2b", "business-to-business", "finanzas", "financial", "pitch"],
        "bio": "Ex-directora de un fondo de Venture Capital. Ayuda a estructurar rondas de inversión."
    },
    {
        "name": "David Gómez", 
        "sector": "E-commerce & Consumer", 
        "keywords": ["marketing", "growth", "ventas", "usuarios", "user", "retencion", "retention", "e-commerce", "consumer"],
        "bio": "Fundador exitoso. Experto en escalar startups desde cero a 10,000 usuarios."
    },
    {
        "name": "Elena Rojas", 
        "sector": "Healthtech & Impact", 
        "keywords": ["operaciones", "producto", "equipo", "escala", "scale", "impacto", "operations"],
        "bio": "Especialista en Product Management y operaciones eficientes."
    }
]

# 3. Interfaz del Usuario (El Emprendedor)
st.subheader("Cuéntanos sobre tu Startup 🚀")
startup_name = st.text_input("Nombre de tu proyecto:")
challenge = st.text_area("Describe tu mayor reto actual (ej. 'Necesitamos levantar capital' o 'No sabemos cómo escalar ventas'):")

# 4. Motor de Emparejamiento (El "Mock AI")
if st.button("Buscar mi Mentor Ideal", type="primary"):
    if not challenge:
        st.warning("Por favor, describe tu reto para hacer el match.")
    else:
        with st.spinner('Analizando tu perfil con el ecosistema del EPIC Lab...'):
            time.sleep(2.5) # Efecto dramático de que la IA está pensando
            
            # Algoritmo simple de coincidencia de palabras
            challenge_lower = challenge.lower()
            best_mentor = None
            highest_score = 0
            
            for mentor in mentors:
                # Calculamos el score basado en cuántas palabras clave coinciden
                matches = sum(1 for word in mentor["keywords"] if word in challenge_lower)
                score = (matches * 25) + random.randint(10, 30) # Añadimos factor aleatorio para simular red neuronal
                score = min(score, 98) # Tope en 98%
                
                if score > highest_score:
                    highest_score = score
                    best_mentor = mentor
            
            # Si no hay coincidencias claras, asigna uno por defecto
            if best_mentor is None or highest_score < 40:
                best_mentor = mentors[0]
                highest_score = random.randint(65, 80)
            
            # 5. Mostrar Resultados
            st.success("¡Match Encontrado!")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric(label="Nivel de Compatibilidad", value=f"{highest_score}%")
                st.markdown(f"### {best_mentor['name']}")
                st.write(f"**Sector:** {best_mentor['sector']}")
                st.write(f"_{best_mentor['bio']}_")
                
            with col2:
                st.markdown("#### 📧 Borrador de Intro Generado")
                st.info(f"Hola {best_mentor['name']},\n\nSoy fundador de {startup_name if startup_name else 'una nueva startup'}. El algoritmo del EPIC Lab nos conectó porque mi reto principal se alinea con tu experiencia. Me encantaría invitarte un café de 15 minutos para escuchar tu feedback.\n\n¡Saludos!")
