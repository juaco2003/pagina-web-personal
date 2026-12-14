
import streamlit as st
from pathlib import Path

# CONFIGURACIÓN DE LA PÁGINA
st.set_page_config(
    page_title="Joaquín Huerta Asís | Portafolio",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ESTILOS
st.markdown("""
<style>
.stApp {
    background-color: #F4F6F9;
    color: #172033;
}

[data-testid="stSidebar"] {
    background-color: #0F172A;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

h1, h2, h3 {
    color: #17304D !important;
    font-family: Georgia, serif;
}

p, li {
    font-family: Arial, sans-serif;
    line-height: 1.7;
}

.presentacion {
    background-color: #0F172A;
    padding: 38px;
    border-radius: 12px;
    border-left: 5px solid #B99B60;
    color: white;
}

.presentacion h1 {
    color: white !important;
    font-size: 42px;
}

.presentacion h3 {
    color: #D4B77E !important;
}

.tarjeta {
    background-color: white;
    padding: 24px;
    border: 1px solid #DCE2E9;
    border-radius: 10px;
    border-top: 4px solid #17304D;
    margin-bottom: 18px;
    min-height: 160px;
    color: #172033;
}

.etiqueta {
    color: #D4B77E;
    font-size: 13px;
    letter-spacing: 3px;
    font-weight: bold;
}

.pie {
    background-color: #0F172A;
    color: #FFFFFF;
    text-align: center;
    padding: 22px;
    border-radius: 8px;
    margin-top: 40px;
    font-size: 13px;
}

[data-testid="stImage"] img {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# MENÚ LATERAL
with st.sidebar:
    st.title("JH | Portafolio")
    st.write("Joaquín Cristian Huerta Asís")
    st.caption("Estudiante de Contabilidad")
    st.divider()

    menu = st.radio(
        "MENÚ DE NAVEGACIÓN",
        [
            "Inicio",
            "Sobre mí",
            "Formación académica",
            "Competencias",
            "Portafolio",
            "Contacto"
        ]
    )

    st.divider()
    st.caption("Contabilidad | Finanzas | Tecnología")

# FUNCIÓN PARA TARJETAS
def tarjeta(titulo, contenido):
    st.markdown(
        f"""
        <div class="tarjeta">
            <h3>{titulo}</h3>
            <p>{contenido}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# INICIO
if menu == "Inicio":
    izquierda, derecha = st.columns([1.8, 1])

    with izquierda:
        st.markdown("""
        <div class="presentacion">
        <span class="etiqueta">PORTAFOLIO PERSONAL</span>

        <h1>
        Joaquín Cristian<br>
        Huerta Asís
        </h1>

        <h3>Estudiante de Contabilidad</h3>

        <p>
        Formación contable, análisis financiero, auditoría
        e innovación tecnológica aplicada a la gestión empresarial.
        </p>

        <p>
        Comprometido con el aprendizaje continuo, la responsabilidad
        profesional y el desarrollo de soluciones que contribuyan
        a una gestión eficiente de las organizaciones.
        </p>
        </div>
        """, unsafe_allow_html=True)

    with derecha:
        ruta_foto = Path("foto_perfil.jpg")
        if ruta_foto.exists():
            st.image(str(ruta_foto), width="stretch")
        else:
            st.info("Fotografía pendiente de cargar.")

    st.divider()
    st.header("Áreas de formación profesional")

    c1, c2 = st.columns(2)

    with c1:
        tarjeta(
            "Contabilidad",
            "Registro, análisis e interpretación de información económica y financiera."
        )
        tarjeta(
            "Auditoría",
            "Evaluación de riesgos, control interno y revisión de información contable."
        )

    with c2:
        tarjeta(
            "Finanzas",
            "Análisis financiero y evaluación de alternativas para la toma de decisiones."
        )
        tarjeta(
            "Tecnología",
            "Aplicación de Python y Excel en la automatización de procesos contables."
        )

# SOBRE MÍ
elif menu == "Sobre mí":
    st.title("Sobre mí")

    st.write("""
    Soy estudiante de Contabilidad de la Universidad Nacional Santiago Antúnez de Mayolo,
    interesado en el análisis financiero, la auditoría, la tributación y la aplicación
    de herramientas tecnológicas en la profesión contable.

    Mi objetivo es desarrollar competencias que me permitan contribuir a la generación
    de información confiable y a la adecuada toma de decisiones en las organizaciones.
    """)

    st.subheader("Objetivo profesional")
    st.write("""
    Consolidar mi formación como futuro contador público, integrando conocimientos técnicos,
    principios éticos y herramientas digitales para responder a las necesidades del entorno empresarial.
    """)

    st.subheader("Principios profesionales")

    c1, c2 = st.columns(2)
    with c1:
        tarjeta("Integridad", "Actuar con honestidad, transparencia y responsabilidad.")
        tarjeta("Compromiso", "Asumir las actividades académicas y profesionales con dedicación.")
    with c2:
        tarjeta("Aprendizaje continuo", "Fortalecer permanentemente mis conocimientos y competencias.")
        tarjeta("Innovación", "Incorporar herramientas tecnológicas para mejorar los procesos contables.")

# FORMACIÓN ACADÉMICA
elif menu == "Formación académica":
    st.title("Formación académica")

    tarjeta(
        "Universidad Nacional Santiago Antúnez de Mayolo",
        "Facultad de Economía y Contabilidad.<br>"
        "Escuela Profesional de Contabilidad.<br>"
        "Estudios universitarios en curso."
    )

    st.subheader("Áreas de estudio")
    st.markdown("""
    - Contabilidad financiera  
    - Contabilidad gubernamental  
    - Auditoría financiera  
    - Auditoría tributaria  
    - Finanzas empresariales  
    - Contabilidad de gestión  
    - Investigación de la ciencia contable  
    - Contabilidad computarizada  
    """)

# COMPETENCIAS
elif menu == "Competencias":
    st.title("Competencias profesionales")

    c1, c2 = st.columns(2)

    with c1:
        tarjeta("Análisis contable", "Interpretación de estados financieros y procesamiento de información contable.")
        tarjeta("Tributación", "Estudio de obligaciones tributarias y comprobantes de pago.")
        tarjeta("Investigación", "Desarrollo de trabajos académicos vinculados con la ciencia contable.")

    with c2:
        tarjeta("Microsoft Excel", "Organización de datos, fórmulas, reportes y análisis financiero.")
        tarjeta("Python", "Procesamiento de datos y automatización de actividades contables.")
        tarjeta("Auditoría y control interno", "Identificación de riesgos y evaluación de procedimientos de control.")

# PORTAFOLIO
elif menu == "Portafolio":
    st.title("Portafolio de proyectos")

    st.write("""
    Proyectos académicos que integran conocimientos contables, financieros y tecnológicos.
    """)

    st.subheader("Automatización de comprobantes de pago")

    a, b, c = st.columns(3)
    a.metric("Facturas procesadas", "50")
    b.metric("Facturas en soles", "27")
    c.metric("Facturas en dólares", "23")

    st.write("""
    Desarrollo de un programa en Python para descargar, leer, organizar y validar
    información de 50 facturas electrónicas mediante herramientas de procesamiento
    documental y reconocimiento óptico de caracteres.
    """)

    st.markdown("""
    **Herramientas utilizadas:**  
    Python, Google Colab, Pandas, PDFPlumber, Tesseract OCR y OpenPyXL.
    """)

    st.caption("La validación realizada es aritmética y no acredita la validez tributaria ante SUNAT.")

    st.divider()

    tarjeta(
        "Auditoría tributaria preventiva",
        "Estudio académico de gastos deducibles, reparos tributarios y determinación del Impuesto a la Renta."
    )

    tarjeta(
        "Política de dividendos",
        "Análisis académico de la distribución de utilidades y decisiones financieras en Alicorp S.A.A."
    )

    tarjeta(
        "Proyectos de inversión",
        "Estudio de herramientas para evaluar la viabilidad económica y financiera de iniciativas empresariales."
    )

# CONTACTO
elif menu == "Contacto":
    st.title("Contacto")

    tarjeta(
        "Joaquín Cristian Huerta Asís",
        "Estudiante de Contabilidad.<br>"
        "Universidad Nacional Santiago Antúnez de Mayolo.<br>"
        "Áncash, Perú."
    )

    st.info("Espacio destinado a futuros datos de contacto y redes profesionales.")

# PIE
st.markdown("""
<div class="pie">
    Joaquín Cristian Huerta Asís | Portafolio personal<br>
    Contabilidad, finanzas e innovación tecnológica<br>
    Desarrollado con Python y Streamlit
</div>
""", unsafe_allow_html=True)
