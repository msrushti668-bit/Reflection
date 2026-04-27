import { NextResponse } from "next/server"
import fs from "fs"

const FILE = "data.json"

export async function POST(req: Request) {
  const body = await req.json()

  let data = []
  if (fs.existsSync(FILE)) {
    data = JSON.parse(fs.readFileSync(FILE, "utf-8"))
  }

  data.push(body)
  fs.writeFileSync(FILE, JSON.stringify(data, null, 2))

  return NextResponse.json({ success: true })
}
