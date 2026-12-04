import { useState } from "react";

export default function app() {
  const [nombre, setNombre] = useState("");
  const enviar = async (e) => {
    e.preventdefault();
    await fetch("http://localhost:8000/ciudades", {
      method: "POST", headers: { "content-type": "application/json" }, body: json.stringify({ nombre}),
    });
    setNombre("");
  };
  return <form onSubmit={enviar}><input value={nombre} onChange={(e) => setNombre(e.target.value)} placeholder="Ciudad" /><button>Guardar</button></form>;
  }