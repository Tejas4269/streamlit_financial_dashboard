import io
from datetime import date

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Financial Transaction Dashboard",
    page_icon="📊",
    layout="wide",
)

REQUIRED_COLUMNS = {
    "transaction_id",
    "customer_id",
    "transaction_date",
    "amount",
    "asset_class",
}


@st.cache_data
def load_sample_data():
    """Load the bundled sample transactions."""
    return pd.read_csv("data/sample_transactions.csv")


def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    """Validate and normalize uploaded transaction data."""
    missing_columns = REQUIRED_COLUMNS.difference(df.columns)
    if missing_columns:
        raise ValueError(
            "Missing required columns: " + ", ".join(sorted(missing_columns))
        )

    result = df.copy()
    result["transaction_date"] = pd.to_datetime(
        result["transaction_date"], errors="coerce"
    )
    result["amount"] = pd.to_numeric(result["amount"], errors="coerce")
    result = result.dropna(
        subset=["transaction_id", "customer_id", "transaction_date", "amount", "asset_class"]
    )
    return result


st.title("📊 Financial Transaction Dashboard")
st.caption("Explore transaction volumes and values across customers and asset classes.")

uploaded_file = st.sidebar.file_uploader(
    "Upload transaction data (CSV or Excel)",
    type=["csv", "xlsx"],
)

try:
    if uploaded_file is None:
        df = load_sample_data()
        st.sidebar.info("Showing bundled sample data.")
    else:
        with st.spinner("Reading your file..."):
            if uploaded_file.name.lower().endswith(".csv"):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)

    df = validate_data(df)

    if df.empty:
        st.warning("No valid transaction rows were found.")
        st.stop()

    min_date = df["transaction_date"].min().date()
    max_date = df["transaction_date"].max().date()

    st.sidebar.subheader("Filters")
    date_range = st.sidebar.date_input(
        "Transaction date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )
    asset_options = sorted(df["asset_class"].astype(str).unique())
    selected_assets = st.sidebar.multiselect(
        "Asset class",
        options=asset_options,
        default=asset_options,
    )
    customer_options = sorted(df["customer_id"].astype(str).unique())
    selected_customers = st.sidebar.multiselect(
        "Customer",
        options=customer_options,
        default=customer_options,
    )

    filtered = df.copy()
    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
        filtered = filtered[
            filtered["transaction_date"].dt.date.between(start_date, end_date)
        ]
    filtered = filtered[
        filtered["asset_class"].astype(str).isin(selected_assets)
        & filtered["customer_id"].astype(str).isin(selected_customers)
    ]

    total_amount = filtered["amount"].sum()
    transaction_count = len(filtered)
    average_amount = filtered["amount"].mean() if transaction_count else 0
    unique_customers = filtered["customer_id"].nunique()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total transaction value", f"{total_amount:,.2f}")
    c2.metric("Transactions", f"{transaction_count:,}")
    c3.metric("Average transaction value", f"{average_amount:,.2f}")
    c4.metric("Unique customers", f"{unique_customers:,}")

    st.subheader("Transaction value by asset class")
    by_asset = (
        filtered.groupby("asset_class", as_index=True)["amount"]
        .sum()
        .sort_values(ascending=False)
    )
    st.bar_chart(by_asset)

    st.subheader("Transaction trend")
    if not filtered.empty:
        daily = (
            filtered.assign(transaction_day=filtered["transaction_date"].dt.date)
            .groupby("transaction_day")["amount"]
            .sum()
        )
        st.line_chart(daily)
    else:
        st.info("No transactions match the selected filters.")

    st.subheader("Transactions")
    display_df = filtered.sort_values("transaction_date", ascending=False)
    st.dataframe(display_df, use_container_width=True, hide_index=True)

    csv_data = display_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download filtered data (CSV)",
        data=csv_data,
        file_name="filtered_transactions.csv",
        mime="text/csv",
    )

    excel_buffer = io.BytesIO()
    with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
        display_df.to_excel(writer, index=False, sheet_name="Transactions")
    st.download_button(
        "Download filtered data (Excel)",
        data=excel_buffer.getvalue(),
        file_name="filtered_transactions.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )

except ValueError as exc:
    st.error(f"Please check your file: {exc}")
except Exception as exc:
    st.error(f"Something went wrong while loading the data: {exc}")
