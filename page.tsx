import { useEffect, useState } from "react"

export default function Dashboard() {
  const [trend, setTrend] = useState<any>(null)

  useEffect(() => {
    fetch("/api/trend")
      .then((res) => res.json())
      .then(setTrend)
  }, [])

  if (!trend) return <div>Loading...</div>

  return (
    <div>
      <h2>7 Day Trend</h2>
      <p>Average Score: {trend.avg}</p>
      <p>Entries: {trend.count}</p>
    </div>
  )
}
