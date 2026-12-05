<div align="center">

# 🌍 HELP International: Country Development Status

**Enter a country's health and economic numbers, and the app tells you whether it is under-developed, developing or developed.**

### 🚀 [**Open the live app**](https://ngo-country-status-by-aviral.streamlit.app/)

<sub>Free hosting puts the app to sleep when nobody uses it. If you see a "Zzzz" page, click the button and it is back in about a minute.</sub>

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Countries](https://img.shields.io/badge/countries-167-success)

</div>

---

## ❓ The problem

HELP International is an NGO with **$10 million** to spend. Which countries need it most? This app puts any country, new or existing, into one of three groups found by clustering 167 countries on 9 indicators.

## 🧪 How to use it

1. Open the [live app](https://ngo-country-status-by-aviral.streamlit.app/).
2. Click an example (**Sweden**, **India** or **Afghanistan**), or type the 9 numbers of your own country.
3. Press **Find the status**. You get the group, plus a table comparing your numbers with the average country in that group.

## 📊 The three groups

| Group | Countries | Child mortality (per 1,000) | Income per person | Life expectancy | Children per woman |
|---|---|---|---|---|---|
| 🔴 **Under-developed** | **48** | **91.6** | **$3,938** | **59.6 yrs** | **4.95** |
| 🟡 Developing | 82 | 21.5 | $12,281 | 72.9 yrs | 2.31 |
| 🟢 Developed | 37 | 5.2 | $41,361 | 80.0 yrs | 1.76 |

The under-developed group is mostly sub-Saharan Africa (Chad, Niger, Burundi, the Central African Republic) plus Afghanistan, Haiti and Yemen. Child mortality there is about **18 times** that of the developed group.

## 🧠 How the model was built

| Step | What |
|---|---|
| 1 | Standardise the 9 indicators (`StandardScaler`) |
| 2 | **PCA** down to 5 components, keeping about 95% of the variance |
| 3 | **KMeans** with 3 clusters (picked with elbow and silhouette plots), silhouette score **0.30** |
| 4 | Agglomerative clustering was tried too, and KMeans scored higher |
| 5 | Save the scaler, PCA and model as `.pkl` files, and load them in the app |

The full study (EDA, outlier handling, elbow and silhouette plots, world map) is in the [Country Segmentation notebook](https://github.com/aviralmeharishi/Machine-Learning/tree/main/Country%20Segmentation%20%28Unsupervised%20Learning%29).

## 📁 Files

| File | What it is |
|---|---|
| `app.py` | The Streamlit app |
| `scaler.pkl` | Standardiser for the 9 indicators |
| `pca.pkl` | PCA with 5 components |
| `model.pkl` | KMeans model with 3 clusters |

## ▶️ Run it yourself

```bash
pip install -r requirements.txt
streamlit run app.py
```

> The `.pkl` files were saved with scikit-learn 1.5.1. A newer version still loads them, with a harmless version warning.

---

<div align="center">

Built by **[Aviral Meharishi](https://github.com/aviralmeharishi)** · [LinkedIn](https://www.linkedin.com/in/aviralmeharishi) · [Email](mailto:aviralmeharishi@gmail.com)

</div>
