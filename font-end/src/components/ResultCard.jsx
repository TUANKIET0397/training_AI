export default function ResultCard({ result }) {
    if (!result) return null

    return (
        <div
            style={{
                border: "1px solid black",
                padding: "10px",
                marginTop: "20px",
            }}
        >
            <h3>Prediction Result</h3>
            <p>Prediction: {result.prediction}</p>
            <p>Probability: {result.probability.toFixed(2)}</p>
            <p>Action: {result.action}</p>

            <h4>User Behavior Summary</h4>
            <p>Total Visit: {result.total_visit}</p>
            <p>Total Time On Site: {result.total_time}</p>
        </div>
    )
}
