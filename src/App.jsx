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

export default function App() {
  const [selectedVideo, setSelectedVideo] = useState(null);

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 font-sans selection:bg-indigo-500 selection:text-white">
      <Navbar />
      <main>
        <Hero />
        <VideoGallery onSelectVideo={setSelectedVideo} />
        <FormulaCheatSheet />
        <WorksheetSearch onSelectVideo={setSelectedVideo} />
        <ExamChallenge />
        <AboutProfe />
      </main>
      <Footer />

      {selectedVideo && (
        <VideoModal
          video={selectedVideo}
          onClose={() => setSelectedVideo(null)}
        />
      )}
    </div>
  );
}
