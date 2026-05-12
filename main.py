import flet as ft

SCAL = 1.5

def main(page: ft.Page):
    page.title = "Flet Music Player"
    page.theme_mode = ft.ThemeMode.DARK

    page.vertical_alignment = ft.CrossAxisAlignment.CENTER
    page.horizontal_alignment = ft.MainAxisAlignment.CENTER


    page.window.height = (844*SCAL)
    page.window.width = (390*SCAL)
    page.window.resizable = False

    page_cont = ft.Row(
      [
        ft.Column(
        [
        ft.Container(
          bgcolor=ft.Colors.BLUE_GREY_900,
          width=int(page.window.width-20),
          height=int(page.window.height/15),
          padding=10,
          content=ft.Row(
              [
                  ft.IconButton(
                      icon=ft.Icons.ARROW_BACK_IOS_NEW,
                      bgcolor=ft.Colors.RED_400,
                      on_click=lambda e: print("Back button clicked"),
                  ),
                  ft.Text(
                      "Flet Music Player",
                      size=24,
                      weight=ft.FontWeight.BOLD,
                      color=ft.Colors.WHITE,
                  ),
              ],
              alignment=ft.MainAxisAlignment.START,
              vertical_alignment=ft.CrossAxisAlignment.CENTER,
          ),
        ),

        ft.Container(

          bgcolor=ft.Colors.WHITE,
          width=int(page.window.width/1.5),
          height=int(page.window.height/1.5),
          padding=10,
          content=ft.Row(
            [
              ft.Text(
              "Cover art placeholder",
              size=24,
              weight=ft.FontWeight.BOLD,
              color=ft.Colors.BLACK,
              )
            ],
          ),
        )
        ]
        )

      ],
      alignment=ft.MainAxisAlignment.CENTER,
      vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    #trying to center the image container
    
    
    page.add(page_cont)

if __name__ == "__main__":
    ft.app(target=main)