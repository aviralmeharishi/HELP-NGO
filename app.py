import pickle

import pandas as pd
import streamlit as st

st.set_page_config(page_title="HELP International: Country Status", page_icon="🌍")

# (label shown on screen, min, max, unit hint) in the same order the scaler was trained on
FEATURES = {
    "child_mort": ("Child mortality", 0.0, 250.0, "deaths of children under 5, per 1,000 live births"),
    "exports": ("Exports", 0.0, 250.0, "% of GDP"),
    "health": ("Health spending", 0.0, 20.0, "% of GDP"),
    "imports": ("Imports", 0.0, 250.0, "% of GDP"),
    "income": ("Income per person", 0.0, 150000.0, "US$ per year"),
    "inflation": ("Inflation", -10.0, 150.0, "% per year"),
    "life_expec": ("Life expectancy", 30.0, 90.0, "years"),
    "total_fer": ("Fertility", 1.0, 9.0, "children per woman"),
    "gdpp": ("GDP per person", 0.0, 150000.0, "US$"),
}

# real values from the 167-country dataset
EXAMPLES = {
    "Sweden": [3.0, 46.2, 9.63, 40.7, 42900.0, 0.991, 81.5, 1.98, 52100.0],
    "India": [58.8, 22.6, 4.05, 27.1, 4410.0, 8.98, 66.2, 2.6, 1350.0],
    "Afghanistan": [90.2, 10.0, 7.58, 44.9, 1610.0, 9.44, 56.2, 5.82, 553.0],
}

# what the three clusters look like on average (from the clustering notebook)
GROUPS = {
    0: ("Under-Developed", "🔴", [91.6, 3938, 59.6, 4.95]),
    2: ("Developing", "🟡", [21.5, 12281, 72.9, 2.31]),
    1: ("Developed", "🟢", [5.2, 41361, 80.0, 1.76]),
}
COMPARE = ["Child mortality (per 1,000)", "Income per person ($)", "Life expectancy (years)", "Children per woman"]


@st.cache_resource
def load_files():
    with open("scaler.pkl", "rb") as f:
        scaler = pickle.load(f)
    with open("pca.pkl", "rb") as f:
        pca = pickle.load(f)
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    return scaler, pca, model


def predict_group(values):
    scaler, pca, model = load_files()
    row = pd.DataFrame([values], columns=list(FEATURES))
    return int(model.predict(pca.transform(scaler.transform(row)))[0])


def fill_example(name):
    for key, value in zip(FEATURES, EXAMPLES[name]):
        st.session_state[key] = value


st.title("🌍 HELP International")
st.subheader("Is this country under-developed, developing or developed?")
st.write("Enter 9 socio-economic and health numbers, or try a real example country.")

st.caption("Try an example:")
buttons = st.columns(len(EXAMPLES))
for col, name in zip(buttons, EXAMPLES):
    col.button(name, on_click=fill_example, args=(name,))

values = []
columns = st.columns(3)
for i, (key, (label, low, high, hint)) in enumerate(FEATURES.items()):
    with columns[i % 3]:
        values.append(st.number_input(label, min_value=low, max_value=high, key=key,
                                      value=EXAMPLES["India"][i], help=hint))

if st.button("Find the status", type="primary"):
    group = predict_group(values)
    name, icon, profile = GROUPS[group]
    st.success(f"{icon} **{name}**")

    mine = [values[0], values[4], values[6], values[7]]
    table = pd.DataFrame({"Your country": mine, f"Average {name} country": profile}, index=COMPARE)
    st.write("How your numbers compare with the average country in this group:")
    st.table(table.style.format("{:,.1f}"))
