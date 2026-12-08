import React, { useState } from 'react';
import Navbar from './components/Navbar.jsx';
import Hero from './components/Hero.jsx';
import VideoGallery from './components/VideoGallery.jsx';
import VideoModal from './components/VideoModal.jsx';
import FormulaCheatSheet from './components/FormulaCheatSheet.jsx';
import WorksheetSearch from './components/WorksheetSearch.jsx';
import ExamChallenge from './components/ExamChallenge.jsx';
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
        <VideoGallery onSelectVideo={setSelectedVideo} />
        <WorksheetSearch onSelectVideo={setSelectedVideo} />
        <FormulaCheatSheet />
        <ExamChallenge />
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
