function WaitingTimeChart({ data }) {
  const history = data?.waiting_history ?? []

  const values = history.slice(-10)

  const maxWaiting = Math.max(
    ...values.map((item) => item.waiting),
    1
  )

  return (
    <div className="dashboard-card">
      <h2>Waiting Time</h2>

      <div className="waiting-chart">
        {values.length === 0 ? (
          <p>No waiting-time data yet</p>
        ) : (
          values.map((item, index) => (
            <div
              className="waiting-bar"
              key={index}
              style={{
                height: `${(item.waiting / maxWaiting) * 100}%`,
              }}
              title={`Step ${item.time}: ${item.waiting.toFixed(2)} s`}
            />
          ))
        )}
      </div>

      <p>Average vehicle waiting time</p>

      <strong>
        {(data?.average_waiting_time ?? 0).toFixed(2)} s
      </strong>
    </div>
  )
}

export default WaitingTimeChart;