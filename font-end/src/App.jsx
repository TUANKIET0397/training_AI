import { useState } from "react"
import "./label.css"

function App() {
    const [formData, setFormData] = useState({
        age: "",
        gender: "",
        income: "",
        city: "",
        visit_count: "",
        time_on_site: "",
        pages_viewed: "",
        cart_items: "",
        previous_purchases: "",
        favorite_category: "",
        device: "",
        is_weekend: "",
    })

    const [result, setResult] = useState(null)
    const [checkHello, setCheckHello] = useState(null)

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: Number(e.target.value),
        })
    }

    const handleSubmit = async () => {
        const response = await fetch("http://127.0.0.1:8000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(formData),
        })

        const data = await response.json()
        setResult(data)
    }

    return (
        <div style={{ padding: "20px" }}>
            <div className="form-group">
                <div className="farAbit">
                    <label htmlFor="age">Tuổi</label>
                    <input
                        id="age"
                        name="age"
                        placeholder="Age"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="gender">Giới tính</label>
                    <input
                        id="gender"
                        name="gender"
                        placeholder="Gender (0/1)"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="income">Thu nhập</label>
                    <input
                        id="income"
                        name="income"
                        placeholder="Income"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="city">Thành phố</label>
                    <input
                        id="city"
                        name="city"
                        placeholder="City"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="visit_count">Số lần ghé thăm</label>
                    <input
                        id="visit_count"
                        name="visit_count"
                        placeholder="Visit Count"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="time_on_site">Thời gian trên trang</label>
                    <input
                        id="time_on_site"
                        name="time_on_site"
                        placeholder="Time on Site"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="pages_viewed">Số trang đã xem</label>
                    <input
                        id="pages_viewed"
                        name="pages_viewed"
                        placeholder="Pages Viewed"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="cart_items">Số sản phẩm trong giỏ</label>
                    <input
                        id="cart_items"
                        name="cart_items"
                        placeholder="Cart Items"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="previous_purchases">Số lần mua trước</label>
                    <input
                        id="previous_purchases"
                        name="previous_purchases"
                        placeholder="Previous Purchases"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="favorite_category">
                        Danh mục yêu thích
                    </label>
                    <input
                        id="favorite_category"
                        name="favorite_category"
                        placeholder="Favorite Category"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="device">Thiết bị</label>
                    <input
                        id="device"
                        name="device"
                        placeholder="Device (0/1)"
                        onChange={handleChange}
                    />
                </div>

                <div className="farAbit">
                    <label htmlFor="is_weekend">Cuối tuần</label>
                    <input
                        id="is_weekend"
                        name="is_weekend"
                        placeholder="Weekend (0/1)"
                        onChange={handleChange}
                    />
                </div>
            </div>
            <br />

            <button onClick={handleSubmit}>Predict</button>

            {result && (
                <div style={{ marginTop: "20px" }}>
                    <h3>Prediction: {result.prediction}</h3>
                    <h3>Probability: {result.probability}</h3>
                    <h3>Action: {result.action}</h3>
                </div>
            )}

            <div>
                <h4>Test Hello API:</h4>
                <button
                    onClick={() => {
                        fetch("http://127.0.0.1:8000/hello")
                            .then((response) => response.json())
                            .then((data) => {
                                console.log(data)
                                setCheckHello(" Hello API called successfully!")
                            })
                    }}
                >
                    Call Hello
                </button>
                <p style={{ paddingTop: 12 }}>Hello will show: {checkHello}</p>
            </div>
        </div>
    )
}

export default App
