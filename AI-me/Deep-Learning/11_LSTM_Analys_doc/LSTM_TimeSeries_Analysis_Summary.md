
# 📊 시계열 분석 프로젝트 요약 (LSTM 기반)

## 1. 📦 라이브러리 임포트 및 설정
- `numpy`, `pandas`, `matplotlib`, `seaborn` 등 데이터 처리 및 시각화 라이브러리 사용
- `tensorflow.keras`, `sklearn` 모듈을 활용한 모델 학습 및 평가
- 랜덤 시드를 고정하여 결과 재현 가능하도록 설정:

```python
np.random.seed(42)
tf.random.set_seed(42)
random.seed(42)
```

---

## 2. 🧹 데이터 로딩 및 전처리
- `LD2011_2014.txt` 데이터를 불러와 전력 사용량을 시간 인덱스로 구성
- 세부 설정:
  - `sep=";"`, `decimal=","`, `index_col=0`, `parse_dates=True`
- 필요한 시계열을 선택하고, 결측값 처리 및 정규화를 통해 학습 준비 완료

---

## 3. ⏱️ 시계열 데이터 구성
- 시계열 데이터에서 입력 시퀀스(X)와 예측 대상(Y)을 구성
- LSTM이 과거 데이터를 기반으로 미래를 예측할 수 있도록 시퀀스 구조로 변환

---

## 4. 🧠 LSTM 모델 구성 및 학습
- LSTM 레이어를 포함한 모델 정의
- 컴파일 설정:
  ```python
  model.compile(loss='mse', optimizer='adam')
  ```
- 학습 수행:
  ```python
  model.fit(x_train, y_train, epochs=..., batch_size=...)
  ```

---

## 5. 📈 예측 및 시각화
- 학습된 모델을 이용해 테스트 데이터에 대해 예측 수행:
  ```python
  y_pred = model.predict(x_test)
  ```
- 예측 결과 시각화:
  ```python
  plt.plot(y_test, label="Actual")
  plt.plot(y_pred, label="Predicted")
  plt.legend()
  plt.show()
  ```

---

## 6. 📉 성능 평가 (미실시)
- 현재 `r2_score`, `MAE`, `MSE` 등 수치 기반 성능 평가 지표는 사용되지 않음
- 추가 제안:
  ```python
  from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

  print("MSE:", mean_squared_error(y_test, y_pred))
  print("MAE:", mean_absolute_error(y_test, y_pred))
  print("R2 :", r2_score(y_test, y_pred))
  ```

---

## 7. 🔍 예측 결과 해석 (시각적 비교 중심)
- 실제 값과 예측 값의 추세가 유사한지 확인
- 추세가 잘 맞다면 LSTM 모델이 시계열 패턴을 잘 학습한 것
- 오차가 크다면 과적합/과소적합 또는 데이터 스케일링 문제 등을 점검

---

## ✅ 요약
- 전처리부터 LSTM 학습까지 일련의 시계열 예측 흐름이 잘 구성됨
- 시각화로 결과를 직관적으로 확인했으며, 성능 평가지표는 향후 추가 필요
