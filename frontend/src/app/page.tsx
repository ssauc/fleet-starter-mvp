"use client";
import { useState } from "react";

export default function Page() {
  const [email, setEmail] = useState("admin@example.com");
  const [password, setPassword] = useState("changeme");
  const API = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

  const login = async () => {
    const r = await fetch(`${API}/auth/login`, {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({ email, password })
    });
    if (!r.ok) { alert("Login failed"); return; }
    const data = await r.json();
    localStorage.setItem("token", data.access_token);
    window.location.href = "/vehicles";
  };

  const signup = async () => {
    const r = await fetch(`${API}/auth/signup`, {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({ email, password })
    });
    if (r.ok) alert("User created, now login.");
    else alert("Signup failed");
  };

  return (
    <main style={{padding: 24, maxWidth: 420, margin: "40px auto"}}>
      <h1 style={{fontSize: 24, fontWeight: "bold"}}>Fleet MVP — Login</h1>
      <div style={{display:"flex", flexDirection:"column", gap: 8, marginTop: 16}}>
        <input placeholder="email" value={email} onChange={e=>setEmail(e.target.value)} style={{padding:8, border:"1px solid #ccc"}} />
        <input type="password" placeholder="password" value={password} onChange={e=>setPassword(e.target.value)} style={{padding:8, border:"1px solid #ccc"}}/>
        <div style={{display:"flex", gap:8}}>
          <button onClick={signup} style={{padding:"8px 12px", border:"1px solid #333"}}>Sign up</button>
          <button onClick={login} style={{padding:"8px 12px", border:"1px solid #333"}}>Login</button>
        </div>
      </div>
    </main>
  );
}
