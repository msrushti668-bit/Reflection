"use client"
import { useState } from "react"

export default function ReflectionForm() {
  const [form, setForm] = useState({
    productive: "yes",
    score: 5,
    learning: "",
    next_action: "",
  })

  const submit = async () => {
    await fetch("/api/reflect", {
      method: "POST",
      body: JSON.stringify({
        ...form,
        date: new Date().toISOString(),
      }),
    })
  }

  return (
    <div>
      <h2>Daily Reflection</h2>

      <select onChange={(e) => setForm({ ...form, productive: e.target.value })}>
        <option value="yes">Productive</option>
        <option value="no">Not Productive</option>
      </select>

      <input
        type="number"
        min={1}
        max={10}
        onChange={(e) => setForm({ ...form, score: Number(e.target.value) })}
      />

      <input
        placeholder="Learning"
        onChange={(e) => setForm({ ...form, learning: e.target.value })}
      />

      <input
        placeholder="Next Action"
        onChange={(e) => setForm({ ...form, next_action: e.target.value })}
      />

      <button onClick={submit}>Submit</button>
    </div>
  )
}
