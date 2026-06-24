import streamlit as st
import re
import random

st.set_page_config(
    page_title="Mini Quiz",
    page_icon="📝"
)

st.title("📝 Generador de Quiz")

texto = st.text_area(
    "Pega un texto aquí",
    height=200
)

def generar_preguntas(texto):

    preguntas = []

    oraciones = re.split(
        r'(?<=[.!?])\s+',
        texto
    )

    for oracion in oraciones:

        palabras = oracion.split()

        palabras_importantes = [
            palabra.strip(".,;:!?")
            for palabra in palabras
            if len(palabra.strip(".,;:!?")) > 4
        ]

        if len(palabras_importantes) == 0:
            continue

        respuesta = random.choice(
            palabras_importantes
        )

        pregunta = oracion.replace(
            respuesta,
            "______",
            1
        )

        preguntas.append({
            "pregunta": pregunta,
            "respuesta": respuesta
        })

    return preguntas[:5]

if texto:

    preguntas = generar_preguntas(texto)

    with st.form("quiz"):

        respuestas = []

        for i, p in enumerate(preguntas):

            st.write(
                f"### Pregunta {i+1}"
            )

            respuesta = st.text_input(
                p["pregunta"],
                key=f"pregunta_{i}"
            )

            respuestas.append(
                respuesta
            )

        enviar = st.form_submit_button(
            "🎯 Calificar"
        )

    if enviar:

        nota = 0

        st.subheader("📊 Resultados")

        for i, p in enumerate(preguntas):

            usuario = (
                respuestas[i]
                .strip()
                .lower()
            )

            correcta = (
                p["respuesta"]
                .strip()
                .lower()
            )

            if usuario != "" and usuario == correcta:

                nota += 1

                st.success(
                    f"✅ Pregunta {i+1}: Correcta"
                )

            else:

                st.error(
                    f"❌ Pregunta {i+1}: Incorrecta"
                )

                st.write(
                    f"Respuesta correcta: **{p['respuesta']}**"
                )

        total = len(preguntas)

        porcentaje = round(
            (nota / total) * 100
        )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "🏆 Puntaje",
                f"{nota}/{total}"
            )

        with col2:
            st.metric(
                "📈 Porcentaje",
                f"{porcentaje}%"
            )

        if porcentaje == 100:

            st.balloons()

            st.success(
                "🌟 ¡Perfecto!"
            )

        elif porcentaje >= 70:

            st.success(
                "👍 Muy bien"
            )

        elif porcentaje >= 50:

            st.warning(
                "🙂 Vas bien"
            )

        else:

            st.error(
                "📚 Sigue practicando"
            )