import { useState } from "react"

export default function PredictForm({ onPredict }) {
    const [form, setForm] = useState({
        user_id: 1,
        age: 25,
        gender: 0,
        income: 500,
        city: 1,
        visit_count: 1,
        time_on_site: 5,
        pages_viewed: 2,
        cart_items: 1,
        previous_purchases: 0,
        favorite_category: 1,
        device: 0,
        is_weekend: 1,
    })

    function handleChange(e) {
        setForm({
            ...form,
            [e.target.name]: Number(e.target.value),
        })
    }

    function handleSubmit(e) {
        e.preventDefault()
        console.log("Sending data:", form) // DEBUG
        onPredict(form)
    }

    return (
        <form onSubmit={handleSubmit}>
            <h2>Customer Behavior Input</h2>

            {Object.keys(form).map((key) => (
                <div key={key}>
                    <label>{key}</label>
                    <input
                        name={key}
                        type="number"
                        value={form[key]}
                        onChange={handleChange}
                    />
                </div>
            ))}

            <button type="submit">Predict</button>
        </form>
    )
}
