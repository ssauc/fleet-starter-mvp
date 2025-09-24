"use client";
import { useEffect, useState } from "react";

type Vehicle = {
  id: string, unit_no: string, vin?: string, make?: string, model?: string, year?: number
};

export default function Vehicles() {
  const [rows, setRows] = useState<Vehicle[]>([]);
  const [unit, setUnit] = useState("");
  const API = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
  const token = typeof window !== "undefined" ? localStorage.getItem("token") : null;

  const load = async () => {
    const r = await fetch(`${API}/vehicles`, { headers: { Authorization: `Bearer ${token}` }});
    if (r.ok) setRows(await r.json());
  };

  const createV = async () => {
    const r = await fetch(`${API}/vehicles`, {
      method: "POST",
      headers: { "Content-Type":"application/json", Authorization: `Bearer ${token}` },
      body: JSON.stringify({ unit_no: unit })
    });
    if (r.ok) { setUnit(""); load(); }
  };

  useEffect(()=>{ if (token) load(); }, [token]);

  return (
    <main style={{padding: 24}}>
      <h1 style={{fontSize: 24, fontWeight:"bold"}}>Vehicles</h1>
      <div style={{display:"flex", gap:8, marginTop: 12}}>
        <input placeholder="Unit #" value={unit} onChange={e=>setUnit(e.target.value)} style={{padding:8, border:"1px solid #ccc"}} />
        <button onClick={createV} style={{padding:"8px 12px", border:"1px solid #333"}}>Add</button>
      </div>
      <ul style={{marginTop:16}}>
        {rows.map(v => <li key={v.id}>{v.unit_no}</li>)}
      </ul>
    </main>
  );
}
