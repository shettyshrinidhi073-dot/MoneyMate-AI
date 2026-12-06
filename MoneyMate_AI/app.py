import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="MoneyMate AI",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Styling ----------
st.markdown("""
<style>
    .main {background-color: #f7f9fc;}
    .hero {
        padding: 1.3rem 1.5rem;
        border-radius: 18px;
        background: linear-gradient(115deg, #123b66, #2878a8);
        color: white;
        margin-bottom: 1rem;
    }
    .hero h1 {color: white; margin-bottom: .25rem;}
    .hero p {color: #eaf4ff; margin: 0;}
    div[data-testid="stMetric"] {
        background: white; padding: 14px; border-radius: 12px;
        border: 1px solid #e7edf4;
    }
    .small-note {color: #64748b; font-size: .85rem;}
</style>
""", unsafe_allow_html=True)

# ---------- Session state ----------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content":
         "Hi! I'm MoneyMate. I can help with budgeting, saving, expenses and basic financial learning. What would you like to know?"}
    ]
if "expenses" not in st.session_state:
    st.session_state.expenses = []

def money(value):
    return f"₹{value:,.2f}"

def reply_to(message):
    text = message.lower().strip()

    if any(word in text for word in ["hello", "hi", "hey"]):
        return "Hello! 👋 Welcome to MoneyMate. Ask me about budgeting, saving, expenses, interest or financial planning."
    if "50/30/20" in text or "50 30 20" in text:
        return ("The 50/30/20 budgeting guideline divides your take-home income into "
                "50% for needs, 30% for wants and 20% for savings or debt repayment. "
                "It is a starting point, not a strict rule.")
    if any(word in text for word in ["budget", "plan my money", "monthly plan"]):
        return ("A simple way to start a budget:\n"
                "1. Write down your monthly income.\n"
                "2. List essential costs such as food, travel and bills.\n"
                "3. Set aside an achievable savings amount.\n"
                "4. Set a limit for optional spending.\n"
                "5. Review your spending at the end of the month.")
    if any(word in text for word in ["save", "saving"]):
        return ("Try setting a realistic savings goal, recording purchases, comparing prices "
                "and waiting before making non-essential purchases. Saving even a small, "
                "regular amount can help build a habit.")
    if any(word in text for word in ["expense", "spending", "spent"]):
        return ("You can record an expense in the **Expense Tracker** section in the sidebar. "
                "Choose a category and amount; the dashboard will update your totals.")
    if "interest" in text:
        return ("Interest is the cost of borrowing money or the return earned on savings. "
                "Simple interest is calculated on the original principal, while compound "
                "interest can also include previously earned interest.")
    if "inflation" in text:
        return ("Inflation is a general increase in prices over time. When prices rise, "
                "the same amount of money may buy fewer goods and services.")
    if any(word in text for word in ["investment", "invest"]):
        return ("Before making an investment decision, learn about risk, time horizon, fees "
                "and diversification. Returns are not guaranteed. This chatbot provides "
                "general education, not personalized investment advice.")
    if any(word in text for word in ["loan", "emi"]):
        return ("A loan is money borrowed that is usually repaid with interest. Before "
                "borrowing, compare the interest rate, total repayment, fees and whether "
                "the instalment fits your budget.")
    if "calculate" in text or "balance" in text:
        return ("Use the **Savings Calculator** in the sidebar: enter your income and "
                "expenses to calculate the amount remaining.")
    if any(word in text for word in ["thank", "thanks"]):
        return "You're welcome! Keep tracking your money and building healthy financial habits. 😊"
    if "help" in text or "what can you do" in text:
        return ("I can explain budgeting, savings, expenses, interest, inflation, loans and "
                "basic investment concepts. I can also help you use the expense tracker "
                "and savings calculator.")
    return ("I don't have a prepared answer for that yet. Try asking about **budgeting, "
            "saving, expenses, interest, inflation, loans** or **investing**.")

# ---------- Sidebar ----------
with st.sidebar:
    st.title("💰 MoneyMate")
    page = st.radio(
        "Navigate",
        ["Dashboard", "AI Chatbot", "Expense Tracker", "Savings Calculator", "About"]
    )
    st.divider()
    st.caption("Private demo: your entries stay in this browser session and are not stored in a database.")

# ---------- Dashboard ----------
if page == "Dashboard":
    st.markdown("""
    <div class="hero">
      <h1>MoneyMate AI</h1>
      <p>Your simple personal finance companion — plan, track and learn.</p>
    </div>
    """, unsafe_allow_html=True)

    df = pd.DataFrame(st.session_state.expenses)
    total = float(df["amount"].sum()) if not df.empty else 0.0
    today_total = float(df[df["date"] == date.today().isoformat()]["amount"].sum()) if not df.empty else 0.0

    c1, c2, c3 = st.columns(3)
    c1.metric("Total expenses recorded", money(total))
    c2.metric("Today's expenses", money(today_total))
    c3.metric("Number of entries", len(df))

    st.subheader("Recent expenses")
    if df.empty:
        st.info("No expenses added yet. Open Expense Tracker in the sidebar to add your first entry.")
    else:
        st.dataframe(df.sort_values("date", ascending=False), use_container_width=True, hide_index=True)
        category_totals = df.groupby("category")["amount"].sum().sort_values(ascending=False)
        st.subheader("Spending by category")
        st.bar_chart(category_totals)

    st.subheader("Quick finance tips")
    st.write("- Make a simple monthly budget.")
    st.write("- Record purchases regularly.")
    st.write("- Set realistic savings goals.")
    st.write("- Review subscriptions and recurring costs.")

# ---------- Chatbot ----------
elif page == "AI Chatbot":
    st.title("🤖 MoneyMate Chatbot")
    st.write("Ask a question about everyday money management. This demo uses built-in responses and does not need an API key.")
    for item in st.session_state.messages:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])

    prompt = st.chat_input("Example: How can I make a monthly budget?")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        answer = reply_to(prompt)
        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.rerun()

    if st.button("Clear chat history"):
        st.session_state.messages = []
        st.rerun()

# ---------- Expense Tracker ----------
elif page == "Expense Tracker":
    st.title("🧾 Expense Tracker")
    st.write("Add an expense to see it in your dashboard.")
    with st.form("expense_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        amount = col1.number_input("Amount (₹)", min_value=0.0, step=10.0, format="%.2f")
        category = col2.selectbox(
            "Category",
            ["Food", "Transport", "Education", "Shopping", "Bills", "Health", "Entertainment", "Other"]
        )
        description = st.text_input("Description", placeholder="e.g. Lunch")
        expense_date = st.date_input("Date", value=date.today())
        submitted = st.form_submit_button("Add expense", type="primary")
        if submitted:
            if amount <= 0:
                st.error("Please enter an amount greater than zero.")
            else:
                st.session_state.expenses.append({
                    "date": expense_date.isoformat(),
                    "category": category,
                    "description": description.strip() or "No description",
                    "amount": float(amount)
                })
                st.success("Expense added successfully!")
                st.rerun()

    if st.session_state.expenses:
        df = pd.DataFrame(st.session_state.expenses)
        st.subheader("Your expense records")
        st.dataframe(df, use_container_width=True, hide_index=True)
        if st.button("Delete all expense records"):
            st.session_state.expenses = []
            st.rerun()
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("Download expenses as CSV", csv, "moneymate_expenses.csv", "text/csv")
    else:
        st.info("Your expense list is empty.")

# ---------- Savings Calculator ----------
elif page == "Savings Calculator":
    st.title("🧮 Savings Calculator")
    st.write("Enter your monthly income and expenses to estimate the amount remaining.")
    income = st.number_input("Monthly income (₹)", min_value=0.0, step=500.0)
    expenses = st.number_input("Monthly expenses (₹)", min_value=0.0, step=500.0)
    if st.button("Calculate balance", type="primary"):
        balance = income - expenses
        a, b, c = st.columns(3)
        a.metric("Monthly income", money(income))
        b.metric("Monthly expenses", money(expenses))
        c.metric("Amount remaining", money(balance))
        if balance > 0:
            st.success("Your income is higher than your expenses. Consider setting a realistic savings goal.")
        elif balance == 0:
            st.warning("Your income and expenses are equal. Review your budget for flexibility.")
        else:
            st.error("Your expenses are higher than your income. Review spending and essential commitments.")

# ---------- About ----------
elif page == "About":
    st.title("About MoneyMate AI")
    st.write("""
    **MoneyMate AI** is a student-friendly personal finance chatbot demonstration.
    It provides predefined educational responses and simple tools for tracking expenses
    and estimating monthly savings.

    **Technology used**
    - Python
    - Streamlit
    - Pandas

    **API requirement:** None. The chatbot works with built-in Python rules and does not
    connect to an external AI model.

    **Limitations:** It is not a generative AI system. It cannot understand every question
    or provide personalized financial, tax, legal or investment advice.
    """)
    st.info("Project purpose: encourage basic financial awareness and responsible money habits.")
