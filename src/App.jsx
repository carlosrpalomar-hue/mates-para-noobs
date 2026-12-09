import React, { useState } from 'react';
import Navbar from './components/Navbar.jsx';
import Hero from './components/Hero.jsx';
import VideoGallery from './components/VideoGallery.jsx';
import VideoModal from './components/VideoModal.jsx';
import PideTuFicha from './components/PideTuFicha.jsx';
import WorksheetSearch from './components/WorksheetSearch.jsx';
import Temario from './components/Temario.jsx';
import AboutProfe from './components/AboutProfe.jsx';
import Footer from './components/Footer.jsx';
import { VIDEO_DATABASE } from './data/videos.js';

// Si la dirección trae ?video=<id de YouTube> (p. ej. un enlace compartido en Classroom),
// la web se abre con ese vídeo ya en pantalla.
function videoFromUrl() {
  const id = new URLSearchParams(window.location.search).get('video');
  return (id && VIDEO_DATABASE.find((v) => v.id === id)) || null;
}

export default function App() {
  const [selectedVideo, setSelectedVideo] = useState(videoFromUrl);
  // Filtro que manda el Temario a «Vídeos» y «Fichas PDF» (curso, tema y búsqueda).
  const [filtro, setFiltro] = useState(null);

  const filtrar = (f, destino) => {
    setFiltro({ ...f, n: Date.now() });
    // Espera a que se pinte la lista ya filtrada y baja a la sección.
    setTimeout(() => document.getElementById(destino)?.scrollIntoView({ behavior: 'smooth' }), 50);
  };

  const closeVideo = () => {
    setSelectedVideo(null);
    // Quita ?video= de la dirección para que al recargar no se vuelva a abrir.
    if (window.location.search.includes('video=')) {
      window.history.replaceState(null, '', window.location.pathname + window.location.hash);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 font-sans selection:bg-indigo-500 selection:text-white">
      <Navbar />
      <main>
        <Hero />
        <Temario onFiltrar={filtrar} />
        <VideoGallery onSelectVideo={setSelectedVideo} filtro={filtro} />
        <WorksheetSearch onSelectVideo={setSelectedVideo} filtro={filtro} />
        <PideTuFicha />
        <AboutProfe />
      </main>
      <Footer />

      {selectedVideo && (
        <VideoModal
          video={selectedVideo}
          onClose={closeVideo}
        />
      )}
    </div>
  );
}
