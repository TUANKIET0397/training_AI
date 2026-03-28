# The ai model analyzes human behavior 👨‍💻

Với dữ liệu được training trước đó sau đó dùng lại:

    import pickle

    model = pickle.load(open("model.pkl", "rb"))
    y_pred = model.predict(X_test)

## Testcase 1 - chắc chắn sẽ Không mua

```bash
{
    "age": 22,
    "gender": 0,
    "income": 600,
    "city": 0,
    "visit_count": 3,
    "time_on_site": 5,
    "pages_viewed": 4,
    "cart_items": 0,
    "previous_purchases": 0,
    "favorite_category": 1,
    "device": 0,
    "is_weekend": 0
}
```

## Testcase 2 - chắc chắn mua

```bash
{
  "age": 30,
  "gender": 1,
  "income": 1200,
  "city": 1,
  "visit_count": 6,
  "time_on_site": 12,
  "pages_viewed": 10,
  "cart_items": 4,
  "previous_purchases": 1,
  "favorite_category": 0,
  "device": 1,
  "is_weekend": 1
}
```

### Luồng hoàn chỉnh:

```bash
User nhập thông tin
        ↓
React gửi JSON
        ↓
FastAPI /predict
        ↓
Model dự đoán
        ↓
Trả về:
{
  prediction: 0,
  action: "Send discount coupon"
}
        ↓
React hiển thị:
"Khách hàng có khả năng KHÔNG mua → Gửi mã giảm giá"
```

![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)

### library

```bash
sqlalchemy: để quản lý cơ sở dữ liệu quan hệ python, cả ORM(object relationship mapping)
```
