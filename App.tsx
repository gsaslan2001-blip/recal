import React, { useState, useEffect } from 'react';
import Layout from './components/Layout';
import FlashcardList from './components/FlashcardList';
import FlashcardEngine from './components/FlashcardEngine';
import Browse from './components/Browse';
import { flashcardData } from './data';
import { loadData, saveData } from './services/storage';

const App: React.FC = () => {
  const [currentView, setCurrentView] = useState('flashcards');
  const [activeStudyUnit, setActiveStudyUnit] = useState<{ lesson: string, unit: string } | null>(null);
  const [data, setData] = useState<any>({ 
    subjects: [], 
    logs: [], 
    reviews: [], 
    progress: {}, 
    customCards: {},
    deletedCardIds: [],
    deletedUnits: {}
  });
  const [loading, setLoading] = useState(true);
  const [selectedLesson, setSelectedLesson] = useState<string | null>(null);

  useEffect(() => {
    const init = async () => {
      const loaded = await loadData();
      setData(loaded);
      setLoading(false);
    };
    init();
  }, []);

  const handleDataUpdate = (newData: any) => {
    const updated = { ...data, ...newData };
    setData(updated);
    saveData(updated);
  };

  const handleStartStudy = (lesson: string, unit: string) => {
    setActiveStudyUnit({ lesson, unit });
    setCurrentView('flashcard-engine');
  };

  if (loading) {
    return <div className="flex h-screen items-center justify-center bg-gray-50 text-indigo-600 font-bold animate-pulse text-xl">RECALL Yükleniyor...</div>;
  }

  return (
    <Layout currentView={currentView} setCurrentView={setCurrentView}>
      {currentView === 'flashcards' && (
        <FlashcardList 
          onStartStudy={handleStartStudy} 
          customCards={data.customCards}
          deletedCardIds={data.deletedCardIds}
          deletedUnits={data.deletedUnits}
          selectedLesson={selectedLesson}
          setSelectedLesson={setSelectedLesson}
        />
      )}
      {currentView === 'flashcard-engine' && activeStudyUnit && (
        <div className="fixed inset-0 z-50 bg-white">
          <FlashcardEngine
            lesson={activeStudyUnit.lesson}
            unit={activeStudyUnit.unit}
            cards={(flashcardData as any)[activeStudyUnit.lesson]?.[activeStudyUnit.unit] || []}
            customCards={data.customCards}
            deletedCardIds={data.deletedCardIds}
            progress={data.progress}
            onUpdateProgress={(newProgress) => handleDataUpdate({ progress: newProgress })}
            onUpdateCustomCards={(newCustom) => handleDataUpdate({ customCards: newCustom })}
            onUpdateDeletedCardIds={(newIds) => handleDataUpdate({ deletedCardIds: newIds })}
            onExit={() => {
              setCurrentView('flashcards');
              setActiveStudyUnit(null);
            }}
          />
        </div>
      )}
      {currentView === 'browse' && (
        <Browse 
          customCards={data.customCards || {}}
          deletedCardIds={data.deletedCardIds || []}
          deletedUnits={data.deletedUnits || {}}
          onUpdateData={handleDataUpdate}
        />
      )}
      {currentView === 'settings' && (
        <div className="p-8 text-center text-gray-500 max-w-md mx-auto pt-24">
          <div className="w-20 h-20 bg-gray-100 rounded-3xl flex items-center justify-center mx-auto mb-6">
            <svg className="w-10 h-10 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"></path><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path></svg>
          </div>
          <h2 className="text-2xl font-bold text-gray-900 mb-2">Ayarlar</h2>
          <p className="mb-8">Verileriniz yerel ve bulut tabanlı olarak senkronize edilmektedir.</p>
          <button
            onClick={() => { if(confirm('Tüm yerel verileriniz silinecek. Emin misiniz?')) { localStorage.clear(); window.location.reload(); } }}
            className="w-full bg-rose-50 text-rose-600 p-5 rounded-2xl font-bold hover:bg-rose-100 transition-all border border-rose-100"
          >
            VERİLERİ SIFIRLA VE ÇIKIŞ YAP
          </button>
        </div>
      )}
    </Layout>
  );
};

export default App;