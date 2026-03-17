import React, { useState, useEffect, useMemo } from 'react';
import { ChevronLeft, Check, RotateCcw, Edit3, Plus, Trash2, X, Save } from 'lucide-react';

interface FlashcardEngineProps {
  lesson: string;
  unit: string;
  cards: any[]; // static cards
  customCards: any;
  deletedCardIds: string[];
  progress: any;
  onUpdateProgress: (newProgress: any) => void;
  onUpdateCustomCards: (newCustom: any) => void;
  onUpdateDeletedCardIds?: (newIds: string[]) => void; // Optional if we want to allow deletion from here
  onExit: () => void;
}

const FlashcardEngine: React.FC<FlashcardEngineProps> = ({ 
  lesson, 
  unit, 
  cards: staticCards, 
  customCards, 
  deletedCardIds, 
  progress,
  onUpdateProgress,
  onUpdateCustomCards,
  onUpdateDeletedCardIds,
  onExit 
}) => {
  const [currentIndex, setCurrentIndex] = useState(0);
  const [isRevealed, setIsRevealed] = useState(false);
  const [isEditModalOpen, setIsEditModalOpen] = useState(false);
  const [editingCard, setEditingCard] = useState<any | null>(null);

  // Merge and filter cards
  const sessionCards = useMemo(() => {
    const filteredStatic = staticCards.map((c: any) => ({
      ...c,
      id: c.id || `${lesson}|${unit}|${c.question}`,
      isStatic: true
    })).filter((c: any) => !deletedCardIds.includes(c.id));

    const unitCustom = (customCards[lesson]?.[unit] || []).map((c: any) => ({
      ...c,
      isStatic: false
    }));

    return [...filteredStatic, ...unitCustom];
  }, [staticCards, customCards, deletedCardIds, lesson, unit]);

  useEffect(() => {
    const unitProgress = progress[lesson]?.[unit] || 0;
    if (unitProgress < sessionCards.length) {
        setCurrentIndex(unitProgress);
    } else {
        setCurrentIndex(0);
    }
  }, [lesson, unit, sessionCards.length]);

  const handleNext = () => {
    if (currentIndex < sessionCards.length - 1) {
      const nextIdx = currentIndex + 1;
      setCurrentIndex(nextIdx);
      setIsRevealed(false);
      
      // Update progress
      const newProgress = { ...progress };
      if (!newProgress[lesson]) newProgress[lesson] = {};
      newProgress[lesson][unit] = nextIdx;
      onUpdateProgress(newProgress);
    } else {
      alert('Ünite bitti!');
      // Clear progress when finished? Or keep at last? 
      // Let's reset for next time
      const newProgress = { ...progress };
      if (newProgress[lesson]) newProgress[lesson][unit] = 0;
      onUpdateProgress(newProgress);
      onExit();
    }
  };

  const handleAgain = () => {
    // Just reset revealed and stay on current card or move it back?
    // Anki style would move it. Manual style: just show it again later.
    // For now, let's just go next but keep progress same? 
    // Simplified: just go next.
    handleNext();
  };

  const handlePrev = () => {
    if (currentIndex > 0) {
      setCurrentIndex(prev => prev - 1);
      setIsRevealed(false);
    }
  };

  const openAddModal = () => {
    setEditingCard({ type: 'recall', question: '', answer: '', context: '', title: '', isCustom: true, id: 'custom_' + Date.now().toString() });
    setIsEditModalOpen(true);
  };

  const openEditModal = () => {
    setEditingCard({ ...sessionCards[currentIndex] });
    setIsEditModalOpen(true);
  };

  const saveCard = () => {
    if (!editingCard) return;
    
    if (editingCard.isStatic) {
        // Clone static to custom and delete static
        if (onUpdateDeletedCardIds) {
            onUpdateDeletedCardIds([...deletedCardIds, editingCard.id]);
        }
        
        const updatedCustom = { ...customCards };
        if (!updatedCustom[lesson]) updatedCustom[lesson] = {};
        if (!updatedCustom[lesson][unit]) updatedCustom[lesson][unit] = [];
        
        updatedCustom[lesson][unit].push({
            ...editingCard,
            id: 'custom_' + Date.now(),
            isStatic: false,
            isCustom: true
        });
        onUpdateCustomCards(updatedCustom);
    } else {
        const updatedCustom = { ...customCards };
        if (!updatedCustom[lesson]) updatedCustom[lesson] = {};
        if (!updatedCustom[lesson][unit]) updatedCustom[lesson][unit] = [];
        const existing = updatedCustom[lesson][unit].findIndex((c: any) => c.id === editingCard.id);
        if (existing !== -1) {
            updatedCustom[lesson][unit][existing] = { ...editingCard };
        } else {
            updatedCustom[lesson][unit].push({ ...editingCard });
        }
        onUpdateCustomCards(updatedCustom);
    }
    
    setIsEditModalOpen(false);
    setEditingCard(null);
  };

  const deleteCard = () => {
    if (!confirm('Bu kartı silmek istediğinize emin misiniz?')) return;
    
    const card = sessionCards[currentIndex];
    if (card.isStatic) {
        if (onUpdateDeletedCardIds) {
            onUpdateDeletedCardIds([...deletedCardIds, card.id]);
        }
    } else {
        const updatedCustom = { ...customCards };
        updatedCustom[lesson][unit] = updatedCustom[lesson][unit].filter((c: any) => c.id !== card.id);
        onUpdateCustomCards(updatedCustom);
    }
    
    setIsEditModalOpen(false);
    setEditingCard(null);
    
    // Adjust index if we were on the last card
    if (sessionCards.length <= 1) {
        onExit();
    } else if (currentIndex >= sessionCards.length - 1) {
        setCurrentIndex(sessionCards.length - 2);
    }
    setIsRevealed(false);
  };

  const formatCloze = (text: string, revealed: boolean) => {
    if (!text) return text;
    const regex = /{{c\d+::(.*?)(?:::(.*?))?}}/g;
    
    if (!revealed) {
      return text.split(regex).map((part, i) => {
        if (i % 3 === 1) {
          return <span key={i} className="bg-indigo-100 text-indigo-700 font-bold px-2 py-0.5 rounded cursor-pointer border-b-2 border-indigo-300 mx-1">[...]</span>;
        }
        if (i % 3 === 2) return null;
        return part;
      });
    }

    return text.split(regex).map((part, i) => {
      if (i % 3 === 1) {
        return <span key={i} className="bg-emerald-100 text-emerald-800 font-bold px-2 py-0.5 rounded mx-1">{part}</span>;
      }
      if (i % 3 === 2) return null;
      return part;
    });
  };

  if (sessionCards.length === 0) return (
    <div className="flex flex-col items-center justify-center h-full p-8 text-center bg-white">
        <div className="w-20 h-20 bg-gray-50 rounded-3xl flex items-center justify-center mb-6">
            <X className="w-10 h-10 text-gray-300" />
        </div>
        <h2 className="text-xl font-bold text-gray-900 mb-2">Kart Bulunamadı</h2>
        <p className="text-gray-500 mb-8">Bu ünitede çalışılacak kart bulunmamaktadır.</p>
        <button onClick={onExit} className="bg-indigo-600 text-white px-8 py-3 rounded-2xl font-bold">Geri Dön</button>
    </div>
  );

  const currentCard = sessionCards[currentIndex];

  return (
    <div className="flex flex-col h-[100dvh] bg-[#fdfdff] overflow-hidden font-sans">
      <div className="flex items-center justify-between px-3 py-2 bg-white/80 backdrop-blur-md border-b sticky top-0 z-20">
        <button onClick={onExit} className="p-2 active:bg-gray-100 rounded-full">
            <ChevronLeft className="w-7 h-7 text-gray-700" />
        </button>
        <div className="text-center px-4 overflow-hidden flex-1">
          <h2 className="text-[10px] font-black text-indigo-400 uppercase tracking-widest truncate">{lesson}</h2>
          <p className="text-sm font-black text-gray-900 truncate leading-tight">{unit}</p>
        </div>
        <div className="flex items-center gap-1">
            <button onClick={openAddModal} className="p-2 text-gray-400"><Plus className="w-6 h-6" /></button>
            <button onClick={openEditModal} className="p-2 text-gray-400"><Edit3 className="w-5 h-5" /></button>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto px-4 pb-40 pt-2 flex flex-col items-center">
        <div className="w-full max-w-lg mb-4 bg-gray-100 h-1 rounded-full overflow-hidden shrink-0">
           <div 
             className="bg-indigo-600 h-full transition-all duration-300" 
             style={{ width: `${((currentIndex + 1) / sessionCards.length) * 100}%` }}
           />
        </div>

        <div 
          onClick={() => !isRevealed && setIsRevealed(true)}
          className={`w-full max-w-lg bg-white rounded-[2rem] shadow-xl shadow-indigo-100/20 border border-gray-100 p-8 flex flex-col min-h-[40dvh] relative transition-all duration-200 ${!isRevealed ? 'active:scale-[0.98] cursor-pointer' : ''}`}
        >
          {currentCard.title && (
            <div className="text-[10px] font-black text-indigo-300 mb-6 uppercase tracking-[0.2em] text-center border-b border-indigo-50 pb-3 truncate">
              {currentCard.title}
            </div>
          )}

          <div className="flex-1 flex flex-col justify-center text-center">
             <div className="space-y-6">
                <div className="text-xl md:text-2xl font-bold text-gray-800 leading-[1.4] whitespace-pre-wrap">
                  {formatCloze(currentCard.question, isRevealed)}
                </div>
                {isRevealed && currentCard.answer && (
                  <div className="pt-8 border-t-2 border-dashed border-indigo-50 animate-in fade-in slide-in-from-top-2 duration-500">
                    <div className="text-lg md:text-xl text-emerald-600 font-extrabold leading-relaxed whitespace-pre-wrap">
                      {currentCard.answer}
                    </div>
                  </div>
                )}
              </div>
            
            {isRevealed && currentCard.context && (
                <div className="mt-10 p-5 bg-indigo-50/50 rounded-2xl text-[14px] text-gray-500 italic text-left leading-relaxed border-l-4 border-indigo-200 animate-in fade-in slide-in-from-bottom-2">
                   <p className="font-bold text-indigo-400 text-[10px] uppercase mb-1 tracking-widest">Açıklama</p>
                   {currentCard.context}
                </div>
            )}
          </div>
        </div>
      </div>

      <div className="fixed bottom-0 inset-x-0 p-4 bg-white/95 backdrop-blur-2xl border-t z-30 safe-area-bottom pb-8">
        <div className="max-w-xl mx-auto flex flex-col gap-4">
          <div className="flex items-center gap-3">
             <div className="flex gap-1">
                <button onClick={handlePrev} className="w-12 h-14 flex items-center justify-center bg-gray-50 text-gray-300 rounded-2xl active:bg-gray-100">
                    <ChevronLeft className="w-6 h-6" />
                </button>
             </div>

             <div className="flex-1">
                {!isRevealed ? (
                    <button 
                    onClick={() => setIsRevealed(true)}
                    className="w-full h-14 bg-indigo-600 text-white rounded-2xl font-black text-lg shadow-lg shadow-indigo-200 active:scale-95 transition-all"
                    >
                    CEVABI GÖSTER
                    </button>
                ) : (
                    <div className="w-full flex gap-3">
                        <button 
                            onClick={handleNext}
                            className="flex-1 h-14 bg-emerald-500 text-white rounded-2xl font-black text-lg shadow-lg shadow-emerald-100 active:scale-95 transition-all"
                        >
                            ANLADIM
                        </button>
                        <button 
                            onClick={handleAgain}
                            className="w-20 h-14 flex flex-col items-center justify-center bg-rose-600 text-white rounded-2xl active:scale-95 transition-all shadow-lg shadow-rose-100 shrink-0"
                        >
                            <RotateCcw className="w-5 h-5 mb-1" />
                            <span className="text-[10px] font-black uppercase">TEKRAR</span>
                        </button>
                    </div>
                )}
             </div>
          </div>
          <div className="text-center font-bold text-gray-300 text-[10px] tracking-widest">
            {currentIndex + 1} / {sessionCards.length}
          </div>
        </div>
      </div>

      {isEditModalOpen && editingCard && (
        <div className="fixed inset-0 z-[100] bg-black/60 backdrop-blur-sm flex items-center justify-center p-4">
            <div className="bg-white w-full max-w-lg rounded-[2.5rem] p-8 space-y-6 shadow-2xl animate-in zoom-in duration-200">
                <h3 className="text-xl font-bold text-gray-800">{editingCard.isStatic ? 'Kartı Görüntüle' : 'Kartı Düzenle'}</h3>
                <div className="space-y-4">
                    <textarea 
                        value={editingCard.question}
                        onChange={e => setEditingCard({...editingCard, question: e.target.value})}
                        className="w-full p-4 bg-gray-50 border border-gray-100 rounded-2xl min-h-[100px]"
                        disabled={editingCard.isStatic}
                    />
                    <textarea 
                        value={editingCard.answer}
                        onChange={e => setEditingCard({...editingCard, answer: e.target.value})}
                        className="w-full p-4 bg-gray-50 border border-gray-100 rounded-2xl min-h-[100px]"
                        disabled={editingCard.isStatic}
                    />
                </div>
                <div className="flex gap-3 pt-4">
                    <button 
                        onClick={deleteCard} 
                        className="p-4 bg-rose-50 text-rose-500 rounded-2xl hover:bg-rose-100 transition-colors"
                    >
                        <Trash2 className="w-6 h-6" />
                    </button>
                    <button 
                        onClick={saveCard} 
                        className="flex-1 bg-indigo-600 text-white p-4 rounded-2xl font-bold active:scale-95 transition-all shadow-lg shadow-indigo-100"
                    >
                        {editingCard.isStatic ? 'GÜNCELLE VE KAYDET' : 'KAYDET'}
                    </button>
                </div>
            </div>
        </div>
      )}
    </div>
  );
};

export default FlashcardEngine;
