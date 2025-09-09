import flet as ft 

def main(paige: ft.Page):
    entrada = ft.TextField(label= "Diga a Temperatura", width=150)
    resultado = ft.Text()

    def limpar_resultado(e):
        resultado.value =""
        page.uptade()

    def c_para_f(e):
        try:
            valor =flot (entrada.value)
            f=(valor* 9/5) + 32
            resultado.value = f"{valor} °C = {f:.2f} °F"
        except:
            resultado.value = "Digite um numero"
            page.update()

    def f_para_c(e):
        try:
            valor =flot (entrada.value)
            f=(valor* -32) *5/9
            resultado.value = f"{valor} °F = {f:.2f} °C"
        except:
            resultado.value = "Digite um numero"
            page.update()

    entrada.on_change = limpar_resultado

    page.add(
        ft.Colum([
            ft.Txet("Conversor de Temperatura")
            entrada, 
            ft.Row(
                ft.ElevatedButton("°C para °F")
            )
        ])
    )
