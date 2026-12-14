import flet as ft
import requests
from datetime import datetime

# 気象庁APIのURL
AREA_URL = "https://www.jma.go.jp/bosai/common/const/area.json"
FORECAST_URL = "https://www.jma.go.jp/bosai/forecast/data/forecast/"


def main(page: ft.Page):
    page.title = "天気予報アプリ"
    page.padding = 20
    page.bgcolor = "#EDF4FC"

    region_title = ft.Text(
        "地域を選択してください",
        size=24,
        weight=ft.FontWeight.BOLD,
        color="#263238",
    )

    forecast_view = ft.ResponsiveRow()

    status = ft.Text(
        "",
        color="#546E7A",
    )

    # 天気に対応するアイコン
    def weather_icon(weather):
        if "晴" in weather:
            return ft.Icons.WB_SUNNY, "#F9A825"
        elif "雪" in weather:
            return ft.Icons.AC_UNIT, "#64B5F6"
        elif "雨" in weather:
            return ft.Icons.UMBRELLA, "#1976D2"
        else:
            return ft.Icons.CLOUD, "#78909C"

    # 選択された地域の天気予報を取得
    def show_forecast(code, name):
        region_title.value = name + "の天気予報"
        forecast_view.controls.clear()
        status.value = "天気情報を取得中..."
        page.update()

        try:
            response = requests.get(
                FORECAST_URL + code + ".json",
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()

            series = data[0]["timeSeries"][0]
            dates = series["timeDefines"]

            # 地域ごとの天気予報を表示
            for area in series["areas"]:
                area_name = area["area"]["name"]
                weathers = area["weathers"]

                for date, weather in zip(dates, weathers):
                    day = datetime.fromisoformat(date)
                    date_text = day.strftime("%m月%d日")

                    icon_name, icon_color = weather_icon(weather)

                    card = ft.Container(
                        col={"sm": 12, "md": 6, "lg": 4},
                        bgcolor="#FFFFFF",
                        border_radius=15,
                        padding=20,
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text(
                                    area_name,
                                    size=16,
                                    weight=ft.FontWeight.BOLD,
                                    color="#263238",
                                ),
                                ft.Text(
                                    date_text,
                                    size=18,
                                    color="#455A64",
                                ),
                                ft.Icon(
                                    icon_name,
                                    size=60,
                                    color=icon_color,
                                ),
                                ft.Text(
                                    weather,
                                    size=14,
                                    color="#263238",
                                    text_align=ft.TextAlign.CENTER,
                                ),
                            ],
                        ),
                    )

                    forecast_view.controls.append(card)

            status.value = (
                "発表機関：" + data[0]["publishingOffice"]
            )

        except (requests.RequestException, KeyError, IndexError, ValueError):
            status.value = "天気情報を取得できませんでした。"

        page.update()

    # 地域一覧
    region_list = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
    )

    # 気象庁APIから地域リストを取得
    try:
        response = requests.get(AREA_URL, timeout=10)
        response.raise_for_status()
        area_data = response.json()

        centers = area_data["centers"]
        offices = area_data["offices"]

        for center_code, center in centers.items():
            children = []

            for office_code in center["children"]:
                if office_code not in offices:
                    continue

                office_name = offices[office_code]["name"]

                children.append(
                    ft.ListTile(
                        title=ft.Text(office_name),
                        leading=ft.Icon(ft.Icons.LOCATION_ON),
                        on_click=lambda e, c=office_code, n=office_name:
                            show_forecast(c, n),
                    )
                )

            region_list.controls.append(
                ft.ExpansionTile(
                    title=ft.Text(center["name"]),
                    controls=children,
                )
            )

    except (requests.RequestException, KeyError, ValueError):
        region_list.controls.append(
            ft.Text("地域リストを取得できませんでした。")
        )

    # 左側の地域選択パネル
    sidebar = ft.Container(
        width=260,
        bgcolor="#FFFFFF",
        padding=15,
        border_radius=15,
        content=ft.Column(
            controls=[
                ft.Text(
                    "地域一覧",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Divider(),
                region_list,
            ],
            expand=True,
        ),
    )

    # 右側の天気予報パネル
    main_panel = ft.Container(
        expand=True,
        padding=15,
        content=ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            controls=[
                region_title,
                status,
                ft.Divider(),
                forecast_view,
                ft.Text(
                    "情報提供：気象庁",
                    color="#78909C",
                ),
            ],
        ),
    )

    # アプリ全体の画面
    page.add(
        ft.Text(
            "天気予報アプリ",
            size=30,
            weight=ft.FontWeight.BOLD,
            color="#1565C0",
        ),
        ft.Row(
            expand=True,
            vertical_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                sidebar,
                main_panel,
            ],
        ),
    )


if __name__ == "__main__":
    ft.run(main)