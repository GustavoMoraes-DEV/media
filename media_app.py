import PyQt6.QtWidgets
import PyQt6.uic

app = PyQt6.QtWidgets.QApplication([])

tela = PyQt6.uic.loadUi("media.ui")

def calcular_media():
    try:
        nota1 = float(tela.txt_first.text())
        nota2 = float(tela.txt_first_2.text())
        nota3 = float(tela.txt_first_3.text())

        media_aluno = (nota1 + nota2 + nota3) / 3
        media_aluno = round(media_aluno, 2)

        tela.labe_resultado.setText(
            f"A média do aluno é {media_aluno}"
        )

    except Exception:
        tela.labe_resultado.setText(
            "Erro: Verifique os valores informados."
        )

# Conecta o botão à função
tela.btn_calculo.clicked.connect(calcular_media)

tela.show()
app.exec()


        
