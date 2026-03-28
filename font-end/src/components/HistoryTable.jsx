export default function HistoryTable({ history }) {
    return (
        <div>
            <h2>User Prediction History</h2>
            <table border="1">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>User ID</th>
                        <th>Probability</th>
                        <th>Prediction</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {history.map((item) => (
                        <tr key={item.id}>
                            <td>{item.id}</td>
                            <td>{item.user_id}</td>
                            <td>{item.probability.toFixed(2)}</td>
                            <td>{item.prediction}</td>
                            <td>{item.action}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    )
}
