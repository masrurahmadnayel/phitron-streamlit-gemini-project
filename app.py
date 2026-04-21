import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image

#title
st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note summary and Quizzess")
st.divider()


#side bar
with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your note",
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files=True
    )

    if images:

        pil_images = []
        for image in images:
            pil_image = Image.open(image)
            pil_images.append(pil_image)

        if len(images) > 3:
            st.error("Uploat at most 3 images")
        else:
            st.subheader("Uploaded images")
            col = st.columns(len(images))
            
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    

    #difficulty
    selected_option = st.selectbox(
        "Enter the difficulty of your quiz",
        ("Easy", "Medium", "Hard"),
        index = None
    )

    preessed = st.button("Click the button to initiate AI", type = "primary")


if preessed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("You must select a difficulty.")

    if images and selected_option:

        #note
        with st.container(border = True):
            st.subheader("Your note")
            
            #gemini response wiil be here
            with st.spinner("AI is writting notes for you"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        #audion transcript
        with st.container(border = True):
            st.subheader("Audio Transcription")
            
            #gemini response wiil be here
            with st.spinner("AI is generating audio for you"):

                generated_notes = generated_notes.replace("#", "")
                generated_notes = generated_notes.replace("*", "")
                generated_notes = generated_notes.replace("-", "")
                generated_notes = generated_notes.replace("`", "")

                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)

        #quiz
        with st.container(border = True):
            st.subheader(f"Quiz ({selected_option} Difficulty)")
            
            #gemini response will be here
            with st.spinner("AI is generatign your quizess"):
                quizzes = quiz_generator(pil_images, selected_option)
                st.markdown(quizzes)
