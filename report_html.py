"""Код для HTML-карточек сгенерирован с помощью LLM для оформления отчёта"""

from html import escape

from IPython.display import HTML, display


def _text_panel(title, text):
    return f"""
    <div style="flex:1 1 270px; min-width:0; border:1px solid #80808060;
                border-radius:8px; padding:12px">
        <strong>{escape(title)}</strong>
        <div style="white-space:pre-wrap; overflow-wrap:anywhere; max-height:380px;
                    overflow:auto; margin-top:8px">{escape(str(text))}</div>
    </div>
    """


def show_comparison(title, examples, notes):
    """Показывает историю, оба ответа, эталон при наличии и заметки к примеру"""
    display(HTML(f"<h2>{escape(title)}</h2>"))
    for number, (row, note) in enumerate(zip(examples.to_dict("records"), notes), start=1):
        heading = row.get("Запрос", "Тестовый пример")
        reference = ""
        if "Reference" in row:
            reference = f"""
            <details style="margin-top:8px">
                <summary style="cursor:pointer">Эталонный ответ</summary>
                {_text_panel("Reference", row["Reference"])}
            </details>
            """
        display(HTML(f"""
        <section style="border:1px solid #80808060; border-radius:10px;
                        padding:14px; margin:0 0 12px; text-align:left">
            <h3 style="margin:0 0 10px">{number}. {escape(heading)}</h3>
            <details open>
                <summary style="cursor:pointer">История диалога</summary>
                {_text_panel("Сообщения", row["История"])}
            </details>
            <p style="line-height:1.55"><strong>Комментарий.</strong> {escape(note)}</p>
            <details>
                <summary style="cursor:pointer">Сравнение ответов моделей</summary>
                <div style="display:flex; flex-wrap:wrap; gap:10px; margin-top:8px">
                    {_text_panel("E0 - Baseline", row["E0 - Baseline"])}
                    {_text_panel("E1 - LoRA", row["E1 - LoRA"])}
                </div>
            </details>
            {reference}
            <details style="margin-top:8px">
                <summary style="cursor:pointer">Длина и повторы</summary>
                <p>{escape(row["Комментарий"])}</p>
            </details>
        </section>
        """))
