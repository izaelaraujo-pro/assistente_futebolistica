import speech_recognition as sr
from gtts import gTTS
import os
import playsound
import webbrowser
from IPython.display import Audio
import wikipedia

wikipedia.set_lang("pt")


def audioToAction():
    print("--ASSISTENTE CRAQUE NETA--")

    def speak(text):
        tts = gTTS(text=text, lang='pt-BR')
        filename = 'voice.mp3'
        try:
            os.remove(filename)
        except OSError:
            pass
        tts.save(filename)
        playsound.playsound(filename)

    def get_audio():
        r = sr.Recognizer()
        with sr.Microphone() as source:
            r.pause_threshold = 1
            r.adjust_for_ambient_noise(
                source, duration=1
            )
            audio = r.listen(source)
            said = ''
            try:
                said = r.recognize_google(audio, language='pt-BR')
                print(said)
            except Exception as e:
                print("Exception " + str(e))
                speak("Desculpe, não entendi.")
        return said

    while True:
        print("Estou escutando...")
        text = get_audio().lower()
        if 'melhor do mundo' in text:
            speak("Cristiano Ronaldo, veja o porquê")
            url = "https://www.youtube.com/watch?v=gG_aHOnTKXI"
            webbrowser.get().open(url)
        elif 'rei do futebol' in text:
            speak("O rei do futebol é brasileiro.")
            url = "https://pt.wikipedia.org/wiki/Pel%C3%A9"
            webbrowser.get().open(url)
        elif 'maior time do mundo' in text:
            speak("O maior time do mundo é o Flamengo.")
        elif 'sair' in text:
            speak("Sair.")
            exit()
        else:
            try:
                resultado = wikipedia.summary(text, sentences=2)
                print("Resultado do Wikipedia:", resultado)
                speak("Segundo o Wikipedia: ")
                speak(resultado)
            except wikipedia.DisambiguationError as e:
                print("Termo ambíguo, pode ser: ", e.options)
                speak(f'''Sua pergunta é um pouco vaga, pode ser
                      uma dessas coisas: {(e.options[:5])}''')
            except wikipedia.PageError:
                print("Não encontrei nada para: ", text)
                speak("Desculpe, não sei.")
            except Exception as e:
                print("Erro ao buscar no Wikipedia: ", e)
                speak("Ocorreu um erro na minha pesquisa.")


def textToAudio():
    print("--CONVERSÃO DE TEXTO PARA ÁUDIO--")
    text_to_say = input("Digite uma mensagem para convertê-la:")

    language = 'pt-br'

    gtts_object = gTTS(
        text=text_to_say,
        lang=language,
        slow=False
    )

    gtts_object.save("messagem.wav")

    Audio("messagem.wav")

    print("Messagem criada! :D")


print("---ASSISTENTE VIRTUAL FUTEBOLÍSTICO---")

acao = int(input('''Digite a ação:
             [1] - Assistente Craque Neta
             Peça algo ou faça uma pergunta que ela faz.
             Sempre em relação ao futebol!
             [2] - Converter um texto para áudio
             Escreva algo e transforme em áudio.
             Seja para mandar para alguém, zoar...
                 Opção: '''))

if acao == 1:
    audioToAction()
elif acao == 2:
    textToAudio()
