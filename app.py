import html

import pandas as pd
import plotly.express as px
import streamlit as st


# -----------------------------------------------------------------------------
# Настройки страницы
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="FinTrack | Личный бюджет",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded",
)


# -----------------------------------------------------------------------------
# Оформление: светлая финансовая панель с тёмной боковой навигацией
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
        :root {
            color-scheme: light;
            --ft-ink: #17263c;
            --ft-muted: #68778c;
            --ft-teal: #087f8c;
            --ft-teal-dark: #066874;
            --ft-mint: #dff5ef;
            --ft-border: #e3eaf1;
            --ft-bg: #f3f6fa;
            --ft-card: #ffffff;
        }

        html, body, [class*="css"] {
            font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        .stApp {
            background:
                radial-gradient(circle at 85% 0%, rgba(8, 127, 140, 0.08), transparent 28%),
                var(--ft-bg);
            color: var(--ft-ink);
        }

        .block-container {
            max-width: 1500px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #17263c 0%, #20364f 100%);
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }

        [data-testid="stSidebar"] * {
            color: #f3f7fb;
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] .stCaption {
            color: #d0dce8 !important;
        }

        [data-testid="stSidebar"] [data-baseweb="input"],
        [data-testid="stSidebar"] [data-baseweb="select"] > div {
            background: #ffffff;
            border-radius: 10px;
        }

        [data-testid="stSidebar"] [data-baseweb="input"] input {
            color: #17263c !important;
        }

        [data-testid="stSidebar"] [data-testid="stSlider"] [role="slider"] {
            background: #55c6bb;
        }

        h1, h2, h3 {
            color: var(--ft-ink) !important;
            letter-spacing: -0.025em;
        }

        h2 {
            font-size: 1.35rem !important;
            font-weight: 720 !important;
        }

        [data-testid="stMarkdownContainer"] p,
        [data-testid="stCaptionContainer"] {
            color: var(--ft-muted);
        }

        .hero {
            position: relative;
            overflow: hidden;
            padding: 1.65rem 1.9rem;
            margin-bottom: 1.35rem;
            border: 1px solid var(--ft-border);
            border-radius: 22px;
            background: linear-gradient(115deg, #ffffff 0%, #f7fcfb 65%, #eaf7f4 100%);
            box-shadow: 0 10px 30px rgba(27, 48, 72, 0.055);
        }

        .hero::after {
            content: "";
            position: absolute;
            width: 220px;
            height: 220px;
            right: -55px;
            top: -105px;
            border-radius: 50%;
            background: rgba(8, 127, 140, 0.08);
        }

        .hero-eyebrow {
            position: relative;
            z-index: 1;
            margin-bottom: 0.45rem;
            color: var(--ft-teal);
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.13em;
        }

        .hero-title {
            position: relative;
            z-index: 1;
            color: var(--ft-ink);
            font-size: clamp(1.7rem, 3vw, 2.35rem);
            font-weight: 800;
            line-height: 1.15;
            letter-spacing: -0.045em;
        }

        .hero-description {
            position: relative;
            z-index: 1;
            max-width: 760px;
            margin-top: 0.55rem;
            color: var(--ft-muted);
            font-size: 0.98rem;
            line-height: 1.55;
        }

        .metric-card {
            min-height: 142px;
            padding: 1.15rem 1.2rem;
            border: 1px solid var(--ft-border);
            border-radius: 17px;
            background: var(--ft-card);
            box-shadow: 0 7px 22px rgba(27, 48, 72, 0.045);
        }

        .metric-title {
            margin-bottom: 0.7rem;
            color: var(--ft-muted);
            font-size: 0.71rem;
            font-weight: 800;
            letter-spacing: 0.075em;
            line-height: 1.4;
            text-transform: uppercase;
        }

        .metric-value {
            color: var(--ft-ink);
            font-size: clamp(1.35rem, 2vw, 1.85rem);
            font-weight: 800;
            line-height: 1.15;
            letter-spacing: -0.035em;
            overflow-wrap: anywhere;
        }

        .metric-sub-ok,
        .metric-sub-warn,
        .metric-sub-neutral {
            margin-top: 0.55rem;
            font-size: 0.78rem;
            font-weight: 650;
            line-height: 1.4;
        }

        .metric-sub-ok { color: #087c63; }
        .metric-sub-warn { color: #b45336; }
        .metric-sub-neutral { color: var(--ft-muted); }

        [data-testid="stForm"] {
            padding: 0.9rem;
            border: 1px solid var(--ft-border);
            border-radius: 15px;
            background: rgba(255, 255, 255, 0.78);
        }

        [data-baseweb="input"] > div,
        [data-baseweb="textarea"] > div {
            border-radius: 10px;
            border-color: #d8e2eb;
        }

        [data-baseweb="input"]:focus-within > div,
        [data-baseweb="textarea"]:focus-within > div {
            border-color: var(--ft-teal) !important;
            box-shadow: 0 0 0 1px var(--ft-teal) !important;
        }

        .stButton > button,
        .stFormSubmitButton > button {
            min-height: 2.55rem;
            border: 1px solid var(--ft-teal) !important;
            border-radius: 10px !important;
            background: var(--ft-teal) !important;
            color: #ffffff !important;
            font-weight: 700 !important;
            transition: background 120ms ease, transform 120ms ease;
        }

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {
            border-color: var(--ft-teal-dark) !important;
            background: var(--ft-teal-dark) !important;
            color: #ffffff !important;
            transform: translateY(-1px);
        }

        [data-testid="stProgressBar"] > div > div {
            background: linear-gradient(90deg, #087f8c, #49b9a6);
            border-radius: 99px;
        }

        [data-testid="stProgressBar"] > div {
            height: 0.55rem;
            border-radius: 99px;
            background: #e6edf2;
        }

        [data-testid="stExpander"] {
            border: 1px solid var(--ft-border);
            border-radius: 14px;
            background: rgba(255, 255, 255, 0.7);
        }

        [data-testid="stAlert"] {
            border-radius: 12px;
        }

        hr {
            border-color: var(--ft-border);
        }

        @media (max-width: 700px) {
            .block-container {
                padding-top: 1rem;
                padding-left: 1rem;
                padding-right: 1rem;
            }

            .hero {
                padding: 1.25rem;
                border-radius: 17px;
            }

            .metric-card {
                min-height: 125px;
                padding: 1rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# Вспомогательные функции
# -----------------------------------------------------------------------------
def format_money(value: int | float) -> str:
    """Форматирует сумму в рублях с разделителями разрядов."""
    rounded_value = int(round(value))
    return f"{rounded_value:,}".replace(",", "\u202f") + " ₽"


def synced_input(
    label: str,
    min_val: int,
    max_val: int,
    default_val: int,
    key_prefix: str,
) -> int:
    """Числовое поле и ползунок с общей синхронизированной величиной."""
    if min_val > max_val:
        raise ValueError("min_val не может быть больше max_val")

    initial_value = min(max(int(default_val), min_val), max_val)
    num_key = f"{key_prefix}_num"
    slider_key = f"{key_prefix}_slider"

    if key_prefix not in st.session_state:
        st.session_state[key_prefix] = initial_value
    if num_key not in st.session_state:
        st.session_state[num_key] = initial_value
    if slider_key not in st.session_state:
        st.session_state[slider_key] = initial_value

    # Восстанавливаем корректное состояние, если оно было изменено извне.
    current_value = min(
        max(int(st.session_state[key_prefix]), min_val),
        max_val,
    )
    st.session_state[key_prefix] = current_value
    st.session_state[num_key] = min(
        max(int(st.session_state[num_key]), min_val),
        max_val,
    )
    st.session_state[slider_key] = min(
        max(int(st.session_state[slider_key]), min_val),
        max_val,
    )

    def update_from_slider() -> None:
        value = int(st.session_state[slider_key])
        st.session_state[key_prefix] = value
        st.session_state[num_key] = value

    def update_from_number() -> None:
        value = int(st.session_state[num_key])
        st.session_state[key_prefix] = value
        st.session_state[slider_key] = value

    st.markdown(f"**{label}**")
    number_col, slider_col = st.columns([1, 1.8])

    with number_col:
        st.number_input(
            "Точное значение",
            min_value=min_val,
            max_value=max_val,
            step=10 if max_val <= 1_000 else 100,
            key=num_key,
            on_change=update_from_number,
            label_visibility="collapsed",
        )

    with slider_col:
        st.slider(
            "Изменить ползунком",
            min_value=min_val,
            max_value=max_val,
            key=slider_key,
            on_change=update_from_slider,
            label_visibility="collapsed",
        )

    return int(st.session_state[key_prefix])


def render_metric_card(title: str, value: str, subtitle: str, subtitle_class: str) -> None:
    """Выводит унифицированную карточку ключевого показателя."""
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-title">{html.escape(title)}</div>
            <div class="metric-value">{html.escape(value)}</div>
            <div class="{subtitle_class}">{html.escape(subtitle)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# -----------------------------------------------------------------------------
# Состояние приложения: финансовые цели
# -----------------------------------------------------------------------------
if "goals_list" not in st.session_state:
    st.session_state.goals_list = [
        {"name": "🎧 Беспроводные наушники", "price": 15_000},
        {"name": "🚲 Электросамокат / велосипед", "price": 40_000},
        {"name": "💻 Игровой ноутбук", "price": 95_000},
    ]


# -----------------------------------------------------------------------------
# Боковая панель: ввод исходных данных
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## Настройки бюджета")
    st.caption("Укажи доходы и расходы — расчёты обновятся автоматически.")

    income = st.number_input(
        "Ежемесячный доход / карманные деньги (₽)",
        min_value=0,
        value=15_000,
        step=500,
        key="monthly_income",
    )
    fixed_expenses = st.number_input(
        "Обязательные расходы в месяц (₽)",
        min_value=0,
        value=4_000,
        step=500,
        key="fixed_expenses",
        help="Например, транспорт, питание, связь и другие регулярные платежи.",
    )

    st.divider()
    st.markdown("### Повседневные расходы")
    st.caption("Переменные траты, которые часто остаются незаметными.")

    coffee = synced_input("Кофе и напитки — в день (₽)", 0, 1_000, 180, "coffee")
    snacks = synced_input("Перекусы и фастфуд — в день (₽)", 0, 1_000, 150, "snacks")
    subs = synced_input("Подписки и игры — в месяц (₽)", 0, 5_000, 600, "subs")
    taxi = synced_input("Такси и спонтанные покупки — в месяц (₽)", 0, 15_000, 1_200, "taxi")


# -----------------------------------------------------------------------------
# Финансовая модель
# -----------------------------------------------------------------------------
DAYS_PER_MONTH = 30
DAYS_PER_YEAR = 365
MONTHS_PER_YEAR = 12

coffee_month = coffee * DAYS_PER_MONTH
snacks_month = snacks * DAYS_PER_MONTH
latte_month = coffee_month + snacks_month + subs + taxi
latte_year = (coffee + snacks) * DAYS_PER_YEAR + (subs + taxi) * MONTHS_PER_YEAR

total_expenses_month = fixed_expenses + latte_month
net_balance_month = income - total_expenses_month

annual_income = income * MONTHS_PER_YEAR
annual_fixed_expenses = fixed_expenses * MONTHS_PER_YEAR
annual_total_expenses = annual_fixed_expenses + latte_year
net_balance_year = annual_income - annual_total_expenses

# Сколько можно направить на цели, если полностью исключить переменные траты.
potential_saved_year = max(0, annual_income - annual_fixed_expenses)
real_saved_year = max(0, net_balance_year)


# -----------------------------------------------------------------------------
# Заголовок и ключевые показатели
# -----------------------------------------------------------------------------
st.markdown(
    """
    <section class="hero">
        <div class="hero-eyebrow">FINTRACK · ЛИЧНЫЕ ФИНАНСЫ</div>
        <div class="hero-title">Бюджет под контролем</div>
        <div class="hero-description">
            Посмотри, как повседневные покупки влияют на бюджет, оцени свободный
            остаток и рассчитай, сколько средств можно направить на свои цели.
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown("## Главные показатели")
metric_cols = st.columns(4)

if net_balance_month >= 0:
    monthly_status = "Положительный остаток за месяц"
    monthly_status_class = "metric-sub-ok"
else:
    monthly_status = f"Дефицит: {format_money(abs(net_balance_month))}"
    monthly_status_class = "metric-sub-warn"

if net_balance_year > 0:
    annual_savings_status = "Прогноз при текущих расходах"
    annual_savings_class = "metric-sub-ok"
elif net_balance_year < 0:
    annual_savings_status = f"Прогнозный дефицит: {format_money(abs(net_balance_year))}"
    annual_savings_class = "metric-sub-warn"
else:
    annual_savings_status = "Доходы равны расходам"
    annual_savings_class = "metric-sub-neutral"

if fixed_expenses <= income:
    potential_status = "При полном отказе от переменных трат"
    potential_class = "metric-sub-ok"
else:
    potential_status = "Обязательные расходы выше дохода"
    potential_class = "metric-sub-warn"

with metric_cols[0]:
    render_metric_card(
        "Баланс за месяц",
        format_money(net_balance_month),
        monthly_status,
        monthly_status_class,
    )

with metric_cols[1]:
    render_metric_card(
        "Эффект латте за год",
        format_money(latte_year),
        "Кофе, перекусы, подписки и спонтанные траты",
        "metric-sub-neutral",
    )

with metric_cols[2]:
    render_metric_card(
        "Накопления за год",
        format_money(real_saved_year),
        annual_savings_status,
        annual_savings_class,
    )

with metric_cols[3]:
    render_metric_card(
        "Потенциал без мелких трат",
        format_money(potential_saved_year),
        potential_status,
        potential_class,
    )

if net_balance_month < 0:
    st.error(
        f"Месячный бюджет уходит в минус на {format_money(abs(net_balance_month))}. "
        "Чтобы выйти в ноль, нужно сократить расходы или увеличить доход минимум на эту сумму в месяц."
    )
elif net_balance_year < 0:
    st.warning(
        f"При пересчёте ежедневных расходов за 365 дней годовой прогноз показывает "
        f"дефицит {format_money(abs(net_balance_year))}. Месячная оценка использует условные 30 дней."
    )

st.divider()


# -----------------------------------------------------------------------------
# Диаграмма бюджета и конструктор финансовых целей
# -----------------------------------------------------------------------------
left_col, right_col = st.columns([1.05, 1.2])

with left_col:
    st.markdown("## Структура расходов")
    st.caption("Распределение расходов и свободного остатка за условный месяц из 30 дней.")

    chart_data = {
        "Категория": [
            "Обязательные расходы",
            "Кофе и напитки",
            "Перекусы и фастфуд",
            "Подписки и игры",
            "Такси и спонтанные покупки",
        ],
        "Сумма (₽)": [fixed_expenses, coffee_month, snacks_month, subs, taxi],
    }

    if net_balance_month > 0:
        chart_data["Категория"].append("Свободный остаток")
        chart_data["Сумма (₽)"].append(net_balance_month)

    chart_df = pd.DataFrame(chart_data)
    chart_df = chart_df.loc[chart_df["Сумма (₽)"] > 0]

    if chart_df.empty:
        st.info("Пока нет расходов для отображения. Измени значения в боковой панели.")
    else:
        color_sequence = ["#8b9bad", "#0b8f9b", "#65b9ad", "#e5a34b", "#d47b72", "#203b57"]
        fig = px.pie(
            chart_df,
            values="Сумма (₽)",
            names="Категория",
            hole=0.64,
            color_discrete_sequence=color_sequence,
        )
        fig.update_traces(
            textposition="inside",
            textinfo="percent",
            textfont=dict(size=12, color="#ffffff"),
            marker=dict(line=dict(color="#ffffff", width=3)),
            hovertemplate="%{label}<br>%{value:,.0f} ₽<extra></extra>",
        )
        fig.update_layout(
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="top",
                y=-0.08,
                xanchor="left",
                x=0,
                font=dict(size=11, color="#526176"),
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter, sans-serif", color="#526176"),
            margin=dict(t=14, b=75, l=8, r=8),
            height=390,
            uniformtext_minsize=10,
            uniformtext_mode="hide",
        )
        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False, "responsive": True},
        )

    if net_balance_month < 0:
        st.caption("Расходы превышают доход: на диаграмме показана структура расходов, без искусственного добавления остатка.")

with right_col:
    st.markdown("## Финансовые цели")
    st.caption("Добавляй покупки или проекты и смотри, насколько они достижимы за год.")

    with st.form("add_goal_form", clear_on_submit=True):
        name_col, price_col, button_col = st.columns([2.1, 1.15, 1])
        with name_col:
            new_name = st.text_input(
                "Название цели",
                placeholder="Например, велосипед или гитара",
                max_chars=60,
                label_visibility="collapsed",
            )
        with price_col:
            new_price = st.number_input(
                "Стоимость цели (₽)",
                min_value=100,
                value=10_000,
                step=500,
                label_visibility="collapsed",
            )
        with button_col:
            submitted = st.form_submit_button("＋ Добавить", use_container_width=True)

    if submitted:
        clean_name = new_name.strip()
        if clean_name:
            st.session_state.goals_list.append(
                {"name": clean_name, "price": int(new_price)}
            )
            st.rerun()
        else:
            st.warning("Введи название цели перед добавлением.")

    if not st.session_state.goals_list:
        st.info("Список целей пока пуст. Добавь первую цель выше.")
    else:
        for index, goal in enumerate(st.session_state.goals_list):
            goal_name = str(goal.get("name", "Без названия"))
            try:
                goal_price = max(100, int(goal.get("price", 100)))
            except (TypeError, ValueError):
                goal_price = 100

            current_progress = min(real_saved_year / goal_price, 1.0)
            current_percent = int(current_progress * 100)

            goal_col, delete_col = st.columns([6, 1])
            with goal_col:
                st.markdown(
                    f"**{html.escape(goal_name)}** · {format_money(goal_price)}",
                    unsafe_allow_html=True,
                )
                st.progress(current_progress)

                if net_balance_year < 0:
                    st.caption("При текущих расходах накопления за год не формируются.")
                elif real_saved_year >= goal_price:
                    st.caption("Цель достижима за год при текущем бюджете.")
                elif potential_saved_year >= goal_price:
                    st.caption(
                        f"Текущий прогноз — {current_percent}%. Цель достижима, "
                        "если сократить переменные расходы."
                    )
                else:
                    st.caption(
                        f"Текущий прогноз — {current_percent}%. Даже без переменных "
                        "расходов этой суммы за год будет недостаточно."
                    )

            with delete_col:
                if st.button(
                    "Удалить",
                    key=f"delete_goal_{index}",
                    help=f"Удалить цель «{goal_name}»",
                    use_container_width=True,
                ):
                    st.session_state.goals_list.pop(index)
                    st.rerun()


# -----------------------------------------------------------------------------
# Детальный отчёт
# -----------------------------------------------------------------------------
st.divider()
with st.expander("Детальный финансовый отчёт"):
    summary_df = pd.DataFrame(
        {
            "Показатель": [
                "Доход",
                "Обязательные расходы",
                "Кофе и напитки",
                "Перекусы и фастфуд",
                "Подписки и игры",
                "Такси и спонтанные покупки",
                "Все переменные расходы («эффект латте»)",
                "Общие расходы",
                "Чистый баланс",
                "Потенциал накоплений без переменных расходов",
            ],
            "В месяц (₽)": [
                income,
                fixed_expenses,
                coffee_month,
                snacks_month,
                subs,
                taxi,
                latte_month,
                total_expenses_month,
                net_balance_month,
                max(0, income - fixed_expenses),
            ],
            "За год (₽)": [
                annual_income,
                annual_fixed_expenses,
                coffee * DAYS_PER_YEAR,
                snacks * DAYS_PER_YEAR,
                subs * MONTHS_PER_YEAR,
                taxi * MONTHS_PER_YEAR,
                latte_year,
                annual_total_expenses,
                net_balance_year,
                potential_saved_year,
            ],
        }
    )

    for amount_column in ("В месяц (₽)", "За год (₽)"):
        summary_df[amount_column] = summary_df[amount_column].map(format_money)

    st.dataframe(
        summary_df,
        use_container_width=True,
        hide_index=True,
    )
    st.caption(
        "Методика: дневные траты умножаются на 30 для месячной оценки и на 365 для годовой. "
        "Подписки, такси и другие месячные расходы умножаются на 12."
    )
