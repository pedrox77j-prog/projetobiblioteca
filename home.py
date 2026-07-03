import flet as ft

def main (page: ft.Page):

    page.window.width = 1000
    page.window.height = 550
    page.padding = 0

    def Dashboard():
        page.window_close()
        return

    def Alunos():
        page.window_close()
        return

    def Livros():
        page.window_close()
        return

    def Emprestimos():
        page.window_close()
        return

    def Sair():
        page.window_close()
        return



    menu = ft.Container(width=150, height= 515, bgcolor='blue'
                        ,content= ft.Column([
                            ft.Button(content="Dashboard", icon=ft.Icons.DASHBOARD, on_click=Dashboard ),
                            ft.Button(content="Aluno", icon=ft.Icons.ACCOUNT_BOX, on_click=Alunos ),
                            ft.Button(content="Livros", icon=ft.Icons.BOOK, on_click=Livros ),
                            ft.Button(content="Empréstimos", icon=ft.Icons.LOOP, on_click=Emprestimos ),
                            ft.Button(content="Sair", icon=ft.Icons.EXIT_TO_APP, on_click=Sair  ),
                            
                          


                        ])
                        )



    page.add(menu)
ft.app(target=main) 
