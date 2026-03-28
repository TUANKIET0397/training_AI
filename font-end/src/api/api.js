const API_URL = "http://127.0.0.1:8005"

export async function predict(data) {
    const res = await fetch(`${API_URL}/predict`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(data),
    })
    return res.json()
}

export async function getHistory(user_id) {
    const res = await fetch(`${API_URL}/history/${user_id}`)
    return res.json()
}
