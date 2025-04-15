
# 🧠 LSTM 딥러닝 모델링 완전 요약 (상세 버전)

---

## 📌 1. LSTM 개념 및 이론 정리

### 🔍 LSTM (Long Short-Term Memory)란?
- RNN(Recurrent Neural Network)의 일종으로, 순차적인 정보(시계열 데이터 등)를 처리하기 위한 모델
- RNN은 시간이 길어질수록 과거 정보가 소실되는 Vanishing Gradient Problem(기울기 소실) 문제가 있음
- LSTM은 이를 극복하기 위해 게이트(Gate) 구조를 도입

### 🧬 내부 구조
- **Forget Gate**: 과거 정보를 얼마나 잊을지 결정  
- **Input Gate**: 현재 입력 정보를 얼마나 저장할지 결정  
- **Output Gate**: 다음 층에 어떤 정보를 출력할지 결정  
- 내부적으로는 셀 상태(Cell State)를 통해 긴 시퀀스의 핵심 정보만 유지

### ✔️ 사용 예시
- 주가 예측, 날씨 예보, 자연어 처리(NLP), 건강 모니터링, 음성 인식 등

---

## 📦 2. 데이터 전처리 (정규화 및 시계열 생성)

### 🧾 코드 예시
```python
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(raw_data)
```

### 🧠 이론 설명
- LSTM은 활성화 함수로 보통 tanh나 sigmoid를 사용하기 때문에 입력 데이터가 0~1 사이 또는 -1~1 사이일 때 학습이 안정됨
- 정규화를 통해 훈련 수렴 속도 향상, 오버슈팅 방지, 숫자 범위 균등화 가능

---

## 🧱 3. 시계열 데이터 생성 (슬라이딩 윈도우)

### 🧾 코드 예시
```python
def imsi(data, window):
    train, target = [], []
    for i in range(len(data) - window):
        train.append(data[i:i+window])
        target.append(data[i+window])
    return np.array(train), np.array(target)
```

### 🧠 이론 설명
- 과거 n개의 데이터를 입력으로 하고, 다음 시점의 값을 예측
- 예: [1,2,3] -> 4, [2,3,4] -> 5
- 슬라이딩 윈도우 방식으로 시퀀스 생성

---

## 🔧 4. LSTM에 맞는 입력 형식으로 변환

### 🧾 코드 예시
```python
X = X.reshape(-1, window, 1)
x_train, x_test, y_train, y_test = train_test_split(X, Y, test_size=0.3)
```

### 🧠 이론 설명
- LSTM 입력은 3차원 텐서: (samples, time steps, features)
  - samples: 전체 샘플 수
  - time steps: 슬라이딩 윈도우 크기
  - features: 각 시점의 특성 수 (단변량이면 1)

---

## 🏗️ 5. 모델 구성

### 🧾 코드 예시
```python
model = Sequential([
    LSTM(10, activation='tanh', input_shape=(window, 1)),
    Dense(1)
])
```

### 🧠 이론 설명
- LSTM(10)은 유닛 수 10개인 LSTM 셀 사용
- Dense(1)은 예측 결과 하나 출력
- 필요시 LSTM 층 여러 개 쌓기, Dropout, BatchNormalization 등 사용 가능

---

## ⚙️ 6. 모델 컴파일 및 학습

### 🧾 코드 예시
```python
model.compile(loss='mse', optimizer='adam')
model.fit(x_train, y_train, epochs=100, validation_split=0.2,
          callbacks=[EarlyStopping(patience=10)])
```

### 🧠 이론 설명
- 손실함수: 회귀 문제 → MSE
- 옵티마이저: Adam → 학습률 자동 조정, 빠른 수렴
- EarlyStopping: 성능 향상 없으면 조기 종료 → 과적합 방지

---

## 📊 7. 모델 평가

### 🧾 코드 예시
```python
from sklearn.metrics import r2_score

pred = model.predict(x_test)
r2 = r2_score(y_test, pred)
print("R² score:", r2)
```

### 🧠 이론 설명
- R² Score는 1에 가까울수록 예측력이 좋음을 의미
- 추가 지표로 RMSE, MAE, MAPE 등을 활용할 수 있음

---

## 🧾 전체 프로세스 요약 테이블

| 단계             | 설명                          | 코드/도구                      |
|------------------|-------------------------------|--------------------------------|
| 데이터 전처리     | 정규화                         | `MinMaxScaler`                |
| 시계열 생성       | 슬라이딩 윈도우로 입력/타깃 구성 | 사용자 함수 (`imsi`)           |
| 입력 형태 변환    | (samples, timesteps, features) | `.reshape`                    |
| 학습/검증 분리    | 훈련/테스트 데이터 나누기      | `train_test_split`            |
| 모델 구성         | LSTM → Dense 구조             | `Sequential`, `LSTM`, `Dense` |
| 모델 학습         | 컴파일 및 학습                | `compile`, `fit`, `EarlyStopping` |
| 모델 평가         | 예측 및 성능 평가             | `predict`, `r2_score`         |

---

## ✅ 결론 및 팁

- LSTM은 시계열 문제 해결에 매우 강력한 도구입니다.
- 데이터 전처리와 윈도우 크기 설정이 핵심이며, 과적합 방지를 위해 조기 종료, 정규화가 중요합니다.
- 구조 확장: 다층 LSTM, Bidirectional LSTM, Attention 등을 추가해 성능 향상 가능
