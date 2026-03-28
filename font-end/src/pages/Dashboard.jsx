import { useState } from "react"
import PredictForm from "../components/PredictForm"
import ResultCard from "../components/ResultCard"
import HistoryTable from "../components/HistoryTable"
import { predict, getHistory } from "../api/api"

export default function Dashboard() {
    const [result, setResult] = useState(null)
    const [history, setHistory] = useState([])

    async function handlePredict(data) {
        const res = await predict(data)
        console.log("Result:", res)
        setResult(res)

        const his = await getHistory(data.user_id)
        setHistory(his)
    }

    return (
        <div>
            <h1>AI Customer Behavior Prediction System</h1>

            <PredictForm onPredict={handlePredict} />
            <ResultCard result={result} />
            <HistoryTable history={history} />
        </div>
    )
}
