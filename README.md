# New York City Taxi Fare Prediction — Regression

A machine learning regression project that predicts NYC taxi fares based on pickup/dropoff coordinates, time of day, and passenger count using a Random Forest model, with a Streamlit web application for fare estimation.

> **Note:** `model.pkl` is 55 MB. It is included in this repo (below GitHub's 100 MB per-file limit) but may trigger a GitHub large-file warning.

---

## English

### About

This project trains a Random Forest regression model on a sample of the NYC Taxi Fare Kaggle dataset to predict the dollar fare of a taxi ride based on geographic and temporal features. The trained model is saved and served through a Streamlit web app where users can input trip details and receive an estimated fare.

### Features

- Regression: predicts dollar fare amount
- Input features: pickup longitude/latitude, dropoff longitude/latitude, passenger count, pickup datetime
- Engineered features: trip distance (Haversine), hour, day of week
- Random Forest regressor (`model.pkl`, 55 MB)
- Streamlit web app for interactive fare estimation

### Dataset

**Source:** [Kaggle — New York City Taxi Fare Prediction](https://www.kaggle.com/c/new-york-city-taxi-fare-prediction)

| File | Size | Status |
|---|---|---|
| `train_sample.csv` | 0.98 MB | ✅ Included (1 % sample) |
| Full `train.csv` | ~5.4 GB | ❌ Not included — download from Kaggle |

> The full training set is ~5.4 GB. Only a 1 % sample is included for reference; the model was trained on a larger subset.

### Model Architecture / Tech Stack

```
Trip Details (coordinates, time, passengers)
→ Feature Engineering (distance, hour, day-of-week)
→ Random Forest Regressor
→ Predicted Fare (USD)
```

**Tech Stack:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Enter pickup/dropoff coordinates, datetime, and passenger count in the Streamlit app to get a predicted fare.

### Requirements

```
pandas
numpy
scikit-learn
streamlit
joblib
```

---

## Türkçe

### Hakkında

Bu proje, coğrafi ve zamansal özellikler temelinde bir taksi yolculuğunun dolar cinsinden ücretini tahmin etmek için NYC Taksi Ücreti Kaggle veri setinin bir örneği üzerinde Rastgele Orman regresyon modeli eğitir. Eğitilen model kaydedilir ve bir Streamlit web uygulamasıyla sunulur.

> **Not:** `model.pkl` 55 MB boyutundadır. GitHub'ın dosya başına 100 MB sınırının altında kaldığından repoya dahil edilmiştir, ancak GitHub büyük dosya uyarısı verebilir.

### Özellikler

- Regresyon: dolar cinsinden ücret tahmini
- Giriş özellikleri: alış/bırakış boylam/enlemi, yolcu sayısı, alış zamanı
- Türetilmiş özellikler: yolculuk mesafesi (Haversine), saat, haftanın günü
- Rastgele Orman regresörü (`model.pkl`, 55 MB)
- Etkileşimli ücret tahmini için Streamlit web uygulaması

### Veri Seti

**Kaynak:** [Kaggle — New York City Taksi Ücreti Tahmini](https://www.kaggle.com/c/new-york-city-taxi-fare-prediction)

| Dosya | Boyut | Durum |
|---|---|---|
| `train_sample.csv` | 0,98 MB | ✅ Dahil (%1 örnek) |
| Tam `train.csv` | ~5,4 GB | ❌ Dahil değil — Kaggle'dan indirin |

> Tam eğitim seti ~5,4 GB'tır. Yalnızca %1'lik bir örnek referans olarak dahil edilmiştir.

### Model Mimarisi / Teknoloji Yığını

```
Yolculuk Detayları (koordinatlar, zaman, yolcular)
→ Özellik Mühendisliği (mesafe, saat, haftanın günü)
→ Rastgele Orman Regresörü
→ Tahmin Edilen Ücret (USD)
```

**Teknoloji Yığını:** Python · scikit-learn · pandas · NumPy · joblib · Streamlit

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit uygulamasına alış/bırakış koordinatlarını, zamanı ve yolcu sayısını girerek tahmini ücreti alın.

### Gereksinimler

```
pandas
numpy
scikit-learn
streamlit
joblib
```
