import flet as ft
from dataclasses import dataclass


@dataclass
class CalcButton(ft.Button):
    expand: int = 1


@dataclass
class DigitButton(CalcButton):
    bgcolor: str = ft.Colors.WHITE_24
    color: str = ft.Colors.WHITE


@dataclass
class ActionButton(CalcButton):
    bgcolor: str = ft.Colors.ORANGE
    color: str = ft.Colors.WHITE


@dataclass
class ExtraActionButton(CalcButton):
    bgcolor: str = ft.Colors.WHITE_70
    color: str = ft.Colors.BLACK


class CalcApp(ft.Container):
    def __init__(self):
        super().__init__()

        self.result = ft.Text(
            value="0",
            color=ft.Colors.WHITE,
            size=20,
        )

        self.width = 350
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = 20
        self.padding = 20

        self.content = ft.Column(
            controls=[
                ft.Row(
                    controls=[self.result],
                    alignment=ft.MainAxisAlignment.END,
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="AC"),
                        ExtraActionButton(content="+/-"),
                        ExtraActionButton(content="%"),
                        ActionButton(content="/"),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="7"),
                        DigitButton(content="8"),
                        DigitButton(content="9"),
                        ActionButton(content="*"),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="4"),
                        DigitButton(content="5"),
                        DigitButton(content="6"),
                        ActionButton(content="-"),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="1"),
                        DigitButton(content="2"),
                        DigitButton(content="3"),
                        ActionButton(content="+"),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="0", expand=2),
                        DigitButton(content="."),
                        ActionButton(content="="),
                    ]
                ),
            ]
        )


def main(page: ft.Page):
    page.title = "電卓アプリ"
    page.add(CalcApp())


if __name__ == "__main__":
    ft.run(main)
