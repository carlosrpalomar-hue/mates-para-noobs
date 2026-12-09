import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import Privacidad from './pages/Privacidad.jsx'
import Baja from './pages/Baja.jsx'
import AvisoLegal from './pages/AvisoLegal.jsx'
import './index.css'

// Páginas sueltas: el servidor (worker/index.js) entrega index.html para estas direcciones.
const PAGINAS = { '/privacidad': Privacidad, '/baja': Baja, '/aviso-legal': AvisoLegal }
const Pagina = PAGINAS[window.location.pathname.replace(/\/$/, '')] || App

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <Pagina />
  </React.StrictMode>,
)
