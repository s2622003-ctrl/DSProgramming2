from dataclasses import field
import math

import flet as ft


@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class ScientificButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_700
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class CalculatorApp(ft.Container):
    def init(self):
        self.reset()
        self.width = 350
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20

        self.result = ft.Text(
            value="0", color=ft.Colors.WHITE, size=30
        )

        # 科学計算モードのボタン
        self.mode_button = ft.Button(
            content="科学計算モード",
            on_click=self.toggle_mode,
        )

        # 科学計算用のボタン
        self.scientific_panel = ft.Column(
            visible=False,
            controls=[
                ft.Text(
                    "科学計算（角度：Deg）",
                    color=ft.Colors.WHITE,
                ),
                ft.Row(
                    controls=[
                        ScientificButton(
                            content="sin",
                            on_click=self.button_clicked,
                        ),
                        ScientificButton(
                            content="cos",
                            on_click=self.button_clicked,
                        ),
                        ScientificButton(
                            content="tan",
                            on_click=self.button_clicked,
                        ),
                    ]
                ),
                ft.Row(
                    controls=[
                        ScientificButton(
                            content="√",
                            on_click=self.button_clicked,
                        ),
                        ScientificButton(
                            content="x²",
                            on_click=self.button_clicked,
                        ),
                        ScientificButton(
                            content="log",
                            on_click=self.button_clicked,
                        ),
                    ]
                ),
            ],
        )

        self.content = ft.Column(
            controls=[
                self.mode_button,
                ft.Row(
                    controls=[self.result],
                    alignment=ft.MainAxisAlignment.END,
                ),
                self.scientific_panel,
                ft.Row(
                    controls=[
                        ExtraActionButton(content="AC", on_click=self.button_clicked),
                        ExtraActionButton(content="+/-", on_click=self.button_clicked),
                        ExtraActionButton(content="%", on_click=self.button_clicked),
                        ActionButton(content="/", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="7", on_click=self.button_clicked),
                        DigitButton(content="8", on_click=self.button_clicked),
                        DigitButton(content="9", on_click=self.button_clicked),
                        ActionButton(content="*", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="4", on_click=self.button_clicked),
                        DigitButton(content="5", on_click=self.button_clicked),
                        DigitButton(content="6", on_click=self.button_clicked),
                        ActionButton(content="-", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="1", on_click=self.button_clicked),
                        DigitButton(content="2", on_click=self.button_clicked),
                        DigitButton(content="3", on_click=self.button_clicked),
                        ActionButton(content="+", on_click=self.button_clicked),
                    ]
                ),
                ft.Row(
                    controls=[
                        DigitButton(content="0", expand=2, on_click=self.button_clicked),
                        DigitButton(content=".", on_click=self.button_clicked),
                        ActionButton(content="=", on_click=self.button_clicked),
                    ]
                ),
            ]
        )

    # 通常モードと科学計算モードの切り替え
    def toggle_mode(self, e):
        self.scientific_panel.visible = not self.scientific_panel.visible

        if self.scientific_panel.visible:
            self.mode_button.content = "通常モード"
        else:
            self.mode_button.content = "科学計算モード"

        self.update()

    # ボタンを押した時の処理
    def button_clicked(self, e):
        data = e.control.content

        try:
            if data == "AC":
                self.result.value = "0"
                self.reset()

            elif self.result.value == "Error":
                self.result.value = "0"
                self.reset()

            elif data in "0123456789.":
                if self.new_operand:
                    self.result.value = "0"
                    self.new_operand = False

                if data == ".":
                    if "." not in self.result.value:
                        self.result.value += "."
                elif self.result.value == "0":
                    self.result.value = data
                else:
                    self.result.value += data

            elif data in ("+", "-", "*", "/"):
                if not self.new_operand:
                    self.result.value = self.calculate(
                        self.operand1,
                        float(self.result.value),
                        self.operator,
                    )
                    self.operand1 = float(self.result.value)

                self.operator = data
                self.new_operand = True

            elif data == "=":
                if not self.new_operand:
                    self.result.value = self.calculate(
                        self.operand1,
                        float(self.result.value),
                        self.operator,
                    )
                    self.reset()
                    self.operand1 = float(self.result.value)

            elif data == "%":
                self.result.value = self.format_number(
                    float(self.result.value) / 100
                )
                self.new_operand = False

            elif data == "+/-":
                self.result.value = self.format_number(
                    -float(self.result.value)
                )
                self.new_operand = False

            elif data in ("sin", "cos", "tan", "√", "x²", "log"):
                self.result.value = self.scientific_calculate(
                    float(self.result.value), data
                )
                self.new_operand = False

        except (ValueError, ZeroDivisionError, OverflowError):
            self.result.value = "Error"
            self.reset()

        self.update()

    # 科学計算の処理
    def scientific_calculate(self, num, operation):
        if operation == "sin":
            result = math.sin(math.radians(num))

        elif operation == "cos":
            result = math.cos(math.radians(num))

        elif operation == "tan":
            angle = math.radians(num)
            if abs(math.cos(angle)) < 1e-12:
                raise ValueError("Undefined")
            result = math.tan(angle)

        elif operation == "√":
            result = math.sqrt(num)

        elif operation == "x²":
            result = num ** 2

        elif operation == "log":
            result = math.log10(num)

        return self.format_number(result)

    # 計算結果の表示形式を整える
    def format_number(self, num):
        if not math.isfinite(num):
            raise ValueError("Invalid number")

        num = round(num, 12)

        if num % 1 == 0:
            return str(int(num))

        return str(num)

    # 四則演算
    def calculate(self, operand1, operand2, operator):
        if operator == "+":
            return self.format_number(operand1 + operand2)

        elif operator == "-":
            return self.format_number(operand1 - operand2)

        elif operator == "*":
            return self.format_number(operand1 * operand2)

        elif operator == "/":
            return self.format_number(operand1 / operand2)

    # 初期化
    def reset(self):
        self.operator = "+"
        self.operand1 = 0
        self.new_operand = True


def main(page: ft.Page):
    page.title = "科学計算電卓"
    page.add(CalculatorApp())


if __name__ == "__main__":
    ft.run(main)
