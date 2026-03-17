import React, { useState, useMemo } from 'react';
import { ChevronRight, Trash2, Plus, Download, X, Upload, Search, Save, Edit3, ChevronLeft, BookOpen } from 'lucide-react';
import { flashcardData } from '../data';

interface BrowseProps {
  customCards: any;
  deletedCardIds: string[];
  deletedUnits: any;
  onUpdateData: (newData: any) => void;
}

const Browse: React.FC<BrowseProps> = ({ customCards, deletedCardIds, deletedUnits, onUpdateData }) => {
  const [selectedLesson, setSelectedLesson] = useState<string | null>(null);
  const [selectedUnit, setSelectedUnit] = useState<string | null>(null);
  const [isBulkAddOpen, setIsBulkAddOpen] = useState(false);
  const [bulkInput, setBulkInput] = useState('');
  const [newUnitName, setNewUnitName] = useState('');
  const [isAddUnitOpen, setIsAddUnitOpen] = useState(false);
  const [editingCard, setEditingCard] = useState<any | null>(null);
  const [isEditModalOpen, setIsEditModalOpen] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');

  const lessons = Object.keys(flashcardData);
  
  const getUnits = (lesson: string) => {
    const staticUnits = (flashcardData as any)[lesson] || {};
    const customUnits = customCards[lesson] || {};
    const deletedInLesson = deletedUnits[lesson] || [];
    
    return Array.from(new Set([...Object.keys(staticUnits), ...Object.keys(customUnits)]))
      .filter(unit => !deletedInLesson.includes(unit));
  };

  const getCards = (lesson: string, unit: string) => {
    const staticCards = (flashcardData as any)[lesson]?.[unit] || [];
    const customList = customCards[lesson]?.[unit] || [];
    
    const filteredStatic = staticCards.map((c: any) => ({ 
      ...c, 
      id: c.id || `${lesson}|${unit}|${c.question}`,
      isStatic: true 
    })).filter((c: any) => !deletedCardIds.includes(c.id));

    return [
      ...filteredStatic,
      ...customList.map((c: any) => ({ ...c, isStatic: false, isCustom: true }))
    ];
  };

  const filteredCards = useMemo(() => {
    if (!selectedLesson || !selectedUnit) return [];
    const all = getCards(selectedLesson, selectedUnit);
    if (!searchTerm) return all;
    const lower = searchTerm.toLowerCase();
    return all.filter(c => 
        c.question.toLowerCase().includes(lower) || 
        c.answer.toLowerCase().includes(lower)
    );
  }, [selectedLesson, selectedUnit, searchTerm, customCards, deletedCardIds]);

  const handleDeleteCard = (lesson: string, unit: string, card: any) => {
    if (!confirm('Bu kartı silmek istediğinize emin misiniz?')) return;
    
    const next: any = {};
    
    if (card.isStatic) {
      next.deletedCardIds = [...deletedCardIds];
      if (!next.deletedCardIds.includes(card.id)) {
        next.deletedCardIds.push(card.id);
      }
    } else {
      next.customCards = { ...customCards };
      if (!next.customCards[lesson]) next.customCards[lesson] = {};
      if (next.customCards[lesson][unit]) {
        next.customCards[lesson][unit] = next.customCards[lesson][unit].filter((c: any) => c.id !== card.id);
      }
    }
    
    onUpdateData(next);
  };

  const handleBulkDelete = () => {
    if (!selectedLesson || !selectedUnit) return;
    if (!confirm(`${selectedUnit} ünitesindeki TÜM kartları (sistem kartları dahil) silmek istediğinize emin misiniz?`)) return;

    const cards = getCards(selectedLesson, selectedUnit);
    const newDeletedIds = [...deletedCardIds];
    
    cards.forEach(c => {
        if (c.isStatic && !newDeletedIds.includes(c.id)) {
            newDeletedIds.push(c.id);
        }
    });

    const updatedCustom = { ...customCards };
    if (updatedCustom[selectedLesson]) {
      updatedCustom[selectedLesson][selectedUnit] = [];
    }

    onUpdateData({ 
        customCards: updatedCustom, 
        deletedCardIds: newDeletedIds 
    });
    
    alert('Ünite temizlendi.');
  };

  const handleBulkAdd = () => {
    if (!selectedLesson || !selectedUnit || !bulkInput.trim()) return;

    const lines = bulkInput.trim().split('\n');
    const newCards: any[] = [];

    lines.forEach(line => {
      // Robust split for soru;cevap --- detay;ünite
      const firstSemi = line.indexOf(';');
      const lastSemi = line.lastIndexOf(';');
      
      if (firstSemi !== -1 && lastSemi !== -1 && firstSemi !== lastSemi) {
        const question = line.substring(0, firstSemi).trim();
        const backFull = line.substring(firstSemi + 1, lastSemi).strip ? line.substring(firstSemi + 1, lastSemi).trim() : line.substring(firstSemi + 1, lastSemi).trim();
        
        let answer = backFull;
        let context = '';
        if (backFull.includes('---')) {
            [answer, context] = backFull.split('---').map(s => s.trim());
        }

        newCards.push({
          id: 'custom_' + Math.random().toString(36).substr(2, 9) + '_' + Date.now(),
          question,
          answer,
          context,
          isCustom: true,
          type: question.includes('{{c1::') ? 'cloze' : 'recall'
        });
      }
    });

    if (newCards.length > 0) {
      const updatedCustom = { ...customCards };
      if (!updatedCustom[selectedLesson]) updatedCustom[selectedLesson] = {};
      updatedCustom[selectedLesson][selectedUnit] = [
        ...(updatedCustom[selectedLesson][selectedUnit] || []),
        ...newCards
      ];
      onUpdateData({ customCards: updatedCustom });
      setBulkInput('');
      setIsBulkAddOpen(false);
      alert(`${newCards.length} kart başarıyla eklendi.`);
    } else {
        alert('Format hatalı. Lütfen "Soru;Cevap --- Detay;Ünite" formatına uyduğunuzdan emin olun.');
    }
  };

  const handleSaveCard = () => {
    if (!editingCard || !selectedLesson || !selectedUnit) return;
    
    if (editingCard.isStatic) {
        // Mark as deleted and clone to custom
        const newDeletedIds = [...deletedCardIds];
        if (!newDeletedIds.includes(editingCard.id)) newDeletedIds.push(editingCard.id);
        
        const updatedCustom = { ...customCards };
        if (!updatedCustom[selectedLesson]) updatedCustom[selectedLesson] = {};
        if (!updatedCustom[selectedLesson][selectedUnit]) updatedCustom[selectedLesson][selectedUnit] = [];
        
        updatedCustom[selectedLesson][selectedUnit].push({
            ...editingCard,
            id: 'custom_' + Date.now(),
            isStatic: false,
            isCustom: true
        });
        
        onUpdateData({ customCards: updatedCustom, deletedCardIds: newDeletedIds });
    } else {
        const updatedCustom = { ...customCards };
        if (updatedCustom[selectedLesson]?.[selectedUnit]) {
            updatedCustom[selectedLesson][selectedUnit] = updatedCustom[selectedLesson][selectedUnit].map((c: any) => 
                c.id === editingCard.id ? { ...editingCard } : c
            );
        }
        onUpdateData({ customCards: updatedCustom });
    }

    setIsEditModalOpen(false);
    setEditingCard(null);
  };

  const handleDeleteUnit = (lesson: string, unit: string) => {
    if (!confirm(`${unit} ünitesini (ve içindeki tüm özel kartları) silmek ve gizlemek istediğinize emin misiniz?`)) return;
    
    const updatedCustom = { ...customCards };
    if (updatedCustom[lesson]) {
        delete updatedCustom[lesson][unit];
    }
    
    const updatedDeletedUnits = { ...deletedUnits };
    if (!updatedDeletedUnits[lesson]) updatedDeletedUnits[lesson] = [];
    if (!updatedDeletedUnits[lesson].includes(unit)) {
        updatedDeletedUnits[lesson].push(unit);
    }
    
    onUpdateData({ customCards: updatedCustom, deletedUnits: updatedDeletedUnits });
    setSelectedUnit(null);
  };

  return (
    <div className="flex h-[100dvh] overflow-hidden bg-gray-50">
      {/* Sidebar */}
      <div className={`${selectedUnit ? 'hidden md:flex' : 'flex'} w-full md:w-80 flex-shrink-0 flex-col border-r border-gray-200 bg-white overflow-hidden`}>
        <div className="p-6 border-b border-gray-100 flex items-center justify-between bg-white shrink-0">
            <h2 className="text-xl font-black text-gray-900 tracking-tight">Kütüphane</h2>
            {selectedLesson && (
                <button onClick={() => {setSelectedLesson(null); setSelectedUnit(null);}} className="text-[10px] font-black text-indigo-600 px-3 py-1.5 bg-indigo-50 rounded-xl uppercase tracking-widest">Dersler</button>
            )}
        </div>
        
        <div className="flex-1 overflow-y-auto p-3 space-y-1">
            {!selectedLesson ? (
                lessons.map(lesson => (
                    <button 
                        key={lesson}
                        onClick={() => setSelectedLesson(lesson)}
                        className="w-full flex items-center justify-between p-4 rounded-2xl hover:bg-gray-50 transition-all group"
                    >
                        <span className="font-bold text-gray-700">{lesson}</span>
                        <ChevronRight className="w-4 h-4 text-gray-300 group-hover:text-indigo-400 transition-colors" />
                    </button>
                ))
            ) : (
                <>
                    <div className="px-4 py-3 flex items-center justify-between">
                        <div className="text-[10px] font-black text-gray-400 uppercase tracking-[0.2em]">{selectedLesson}</div>
                        <button onClick={() => setIsAddUnitOpen(true)} className="p-1.5 hover:bg-indigo-50 text-indigo-400 rounded-xl transition-colors">
                            <Plus className="w-4 h-4" />
                        </button>
                    </div>
                    {getUnits(selectedLesson).map(unit => (
                        <div key={unit} className="group relative">
                            <button 
                                onClick={() => setSelectedUnit(unit)}
                                className={`w-full flex items-center justify-between p-4 rounded-2xl transition-all ${selectedUnit === unit ? 'bg-indigo-50 text-indigo-600' : 'hover:bg-gray-50 text-gray-700'}`}
                            >
                                <span className="font-bold truncate pr-8">{unit}</span>
                            </button>
                            <button 
                                onClick={(e) => { e.stopPropagation(); handleDeleteUnit(selectedLesson, unit); }}
                                className="absolute right-4 top-1/2 -translate-y-1/2 p-2 text-gray-300 hover:text-rose-500 opacity-0 group-hover:opacity-100 transition-all"
                            >
                                <Trash2 className="w-4 h-4" />
                            </button>
                        </div>
                    ))}
                </>
            )}
        </div>
      </div>

      {/* Content */}
      <div className={`${!selectedUnit ? 'hidden md:flex' : 'flex'} flex-1 flex flex-col min-w-0 bg-gray-50 overflow-hidden`}>
        {selectedUnit ? (
          <>
            <div className="p-4 md:p-6 bg-white border-b border-gray-200 flex flex-col gap-4 shrink-0">
              <div className="flex items-center gap-3">
                <button onClick={() => setSelectedUnit(null)} className="md:hidden p-2 -ml-2 text-gray-400"><ChevronLeft className="w-6 h-6" /></button>
                <div className="flex-1 min-w-0">
                  <h3 className="text-xl md:text-2xl font-black text-gray-900 leading-tight truncate">{selectedUnit}</h3>
                </div>
              </div>
              
              <div className="flex flex-col md:flex-row gap-3">
                <div className="relative flex-1">
                    <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
                    <input 
                        type="text"
                        placeholder="Kartlarda ara..."
                        value={searchTerm}
                        onChange={e => setSearchTerm(e.target.value)}
                        className="w-full pl-11 pr-4 py-3 bg-gray-50 border border-gray-100 rounded-2xl focus:ring-2 focus:ring-indigo-500 outline-none font-medium text-sm"
                    />
                </div>
                <div className="flex gap-2">
                    <button onClick={() => setIsBulkAddOpen(true)} className="flex items-center gap-2 px-5 py-3 bg-indigo-600 text-white rounded-2xl font-bold text-xs shadow-lg shadow-indigo-100 active:scale-95 transition-all">
                        <Upload className="w-4 h-4" /> Toplu Ekle
                    </button>
                    <button onClick={handleBulkDelete} className="flex items-center gap-2 px-5 py-3 bg-rose-50 text-rose-600 rounded-2xl font-bold text-xs hover:bg-rose-100 active:scale-95 transition-all">
                        <Trash2 className="w-4 h-4" /> Tümünü Sil
                    </button>
                </div>
              </div>
            </div>

            <div className="flex-1 overflow-y-auto p-4 md:p-8 space-y-4">
              {filteredCards.length > 0 ? filteredCards.map((card, idx) => (
                <div 
                    key={card.id || idx} 
                    onClick={() => { setEditingCard({...card}); setIsEditModalOpen(true); }}
                    className="bg-white p-6 rounded-[2rem] border border-gray-100 shadow-sm flex flex-col gap-4 relative group cursor-pointer active:scale-[0.99] transition-all hover:border-indigo-100"
                >
                  <div className="flex justify-between items-start gap-4">
                    <div className="flex-1">
                        <div className="text-[10px] font-black text-indigo-400 mb-2 uppercase tracking-widest">Soru / Not</div>
                        <p className="text-gray-900 font-bold text-lg leading-relaxed">{card.question}</p>
                    </div>
                    <button 
                        onClick={(e) => { e.stopPropagation(); handleDeleteCard(selectedLesson!, selectedUnit, card); }}
                        className="p-2 text-gray-300 hover:text-rose-500 transition-colors"
                    >
                        <Trash2 className="w-5 h-5" />
                    </button>
                  </div>
                  <div className="pt-4 border-t border-gray-50">
                    <div className="text-[10px] font-black text-emerald-400 mb-2 uppercase tracking-widest">Cevap</div>
                    <p className="text-emerald-700 font-extrabold leading-relaxed">{card.answer}</p>
                  </div>
                  {card.context && (
                    <div className="p-4 bg-gray-50 rounded-2xl border-l-4 border-indigo-100">
                        <div className="text-[10px] font-black text-gray-400 mb-1 uppercase tracking-widest">Açıklama</div>
                        <p className="text-gray-500 text-sm italic">{card.context}</p>
                    </div>
                  )}
                  {card.isStatic && (
                    <div className="absolute top-6 right-12 px-2 py-1 bg-gray-100 rounded text-[8px] font-bold text-gray-400 uppercase tracking-tighter">Sistem Kartı</div>
                  )}
                </div>
              )) : (
                <div className="flex flex-col items-center justify-center p-20 text-center">
                    <div className="w-16 h-16 bg-gray-100 rounded-2xl flex items-center justify-center mb-4"><Search className="w-8 h-8 text-gray-300"/></div>
                    <p className="font-bold text-gray-400">Aradığınız kriterde kart bulunamadı.</p>
                </div>
              )}
            </div>
          </>
        ) : (
          <div className="flex-1 flex flex-col items-center justify-center p-12 text-center bg-gray-50">
            <div className="w-24 h-24 bg-white rounded-3xl flex items-center justify-center shadow-xl shadow-indigo-100/50 mb-8 transform -rotate-6">
                <BookOpen className="w-12 h-12 text-indigo-200" />
            </div>
            <h3 className="text-2xl font-black text-gray-900 mb-3">Kütüphane Yönetimi</h3>
            <p className="text-gray-500 max-w-sm font-medium leading-relaxed">Ders ve ünite seçerek kartları yönetebilir, toplu ekleme veya silme yapabilirsiniz.</p>
          </div>
        )}
      </div>

      {/* Bulk Add Modal */}
      {isBulkAddOpen && (
        <div className="fixed inset-0 z-[100] bg-black/60 backdrop-blur-sm flex items-center justify-center p-4">
            <div className="bg-white w-full max-w-2xl rounded-[2.5rem] p-8 space-y-6 shadow-2xl animate-in zoom-in duration-200 overflow-hidden flex flex-col">
                <div className="flex justify-between items-center">
                    <h3 className="text-2xl font-black text-gray-800">Toplu Yükleme</h3>
                    <button onClick={() => setIsBulkAddOpen(false)} className="p-2 bg-gray-100 rounded-full hover:bg-gray-200 transition-colors"><X className="w-5 h-5"/></button>
                </div>

                <div className="space-y-4 flex-1 overflow-y-auto">
                    <div className="p-5 bg-indigo-50 rounded-2xl text-xs text-indigo-700 leading-relaxed font-bold border border-indigo-100">
                        Format: Soru;Cevap --- Detay;Ünite<br/>
                        Örn: Apex neresidir?;Kök ucudur --- En uç nokta;Endodonti
                    </div>
                    <textarea 
                        value={bulkInput}
                        onChange={e => setBulkInput(e.target.value)}
                        className="w-full p-6 bg-gray-50 border border-gray-100 rounded-[2rem] focus:ring-2 focus:ring-indigo-500 outline-none min-h-[300px] text-sm font-bold"
                        placeholder="Soru 1;Cevap 1 --- Detay 1;Ünite 1..."
                    />
                </div>

                <div className="flex gap-4 p-2">
                    <button onClick={() => setIsBulkAddOpen(false)} className="flex-1 bg-gray-100 text-gray-700 p-5 rounded-2xl font-bold active:scale-95 transition-all">İPTAL</button>
                    <button onClick={handleBulkAdd} disabled={!bulkInput.trim()} className="flex-[2] bg-indigo-600 disabled:bg-gray-200 text-white p-5 rounded-2xl font-bold shadow-lg shadow-indigo-200 active:scale-95 transition-all">YÜKLEMEYİ BAŞLAT</button>
                </div>
            </div>
        </div>
      )}

      {/* Edit Modal */}
      {isEditModalOpen && editingCard && (
        <div className="fixed inset-0 z-[100] bg-black/60 backdrop-blur-sm flex items-center justify-center p-4">
            <div className="bg-white w-full max-w-lg rounded-[2.5rem] p-8 space-y-6 shadow-2xl animate-in zoom-in duration-200">
                <h3 className="text-xl font-black text-gray-800">{editingCard.isStatic ? 'Sistem Kartını Düzenle' : 'Kart Düzenle'}</h3>
                <div className="space-y-4">
                    <textarea 
                        value={editingCard.question}
                        onChange={e => setEditingCard({...editingCard, question: e.target.value})}
                        className="w-full p-5 bg-gray-50 border border-gray-100 rounded-2xl min-h-[120px] font-bold"
                        placeholder="Soru..."
                    />
                    <textarea 
                        value={editingCard.answer}
                        onChange={e => setEditingCard({...editingCard, answer: e.target.value})}
                        className="w-full p-5 bg-gray-50 border border-gray-100 rounded-2xl min-h-[120px] font-bold text-emerald-700"
                        placeholder="Cevap..."
                    />
                </div>
                <div className="flex gap-3 pt-4">
                    <button onClick={() => { handleDeleteCard(selectedLesson!, selectedUnit!, editingCard); setIsEditModalOpen(false); }} className="p-5 bg-rose-50 text-rose-500 rounded-2xl hover:bg-rose-100"><Trash2 className="w-6 h-6" /></button>
                    <button onClick={handleSaveCard} className="flex-1 bg-indigo-600 text-white p-5 rounded-2xl font-black shadow-lg shadow-indigo-200 active:scale-95">DEĞİŞİKLİKLERİ KAYDET</button>
                </div>
            </div>
        </div>
      )}

      {/* Add Unit Modal */}
      {isAddUnitOpen && (
        <div className="fixed inset-0 z-[100] bg-black/60 backdrop-blur-sm flex items-center justify-center p-4">
            <div className="bg-white w-full max-w-md rounded-[2.5rem] p-8 space-y-6 shadow-2xl">
                <h3 className="text-xl font-black text-gray-800">Yeni Ünite</h3>
                <input 
                    type="text"
                    value={newUnitName}
                    onChange={e => setNewUnitName(e.target.value)}
                    className="w-full p-5 bg-gray-50 border border-gray-100 rounded-2xl font-bold"
                    placeholder="Ünite adı..."
                    autoFocus
                />
                <div className="flex gap-4">
                    <button onClick={() => setIsAddUnitOpen(false)} className="flex-1 bg-gray-100 p-4 rounded-2xl font-bold">Vazgeç</button>
                    <button onClick={() => {
                        if (!selectedLesson || !newUnitName.trim()) return;
                        const updatedCustom = { ...customCards };
                        if (!updatedCustom[selectedLesson]) updatedCustom[selectedLesson] = {};
                        if (!updatedCustom[selectedLesson][newUnitName.trim()]) {
                            updatedCustom[selectedLesson][newUnitName.trim()] = [];
                            onUpdateData({ customCards: updatedCustom });
                            setSelectedUnit(newUnitName.trim());
                            setNewUnitName('');
                            setIsAddUnitOpen(false);
                        } else {
                            alert('Bu ünite zaten mevcut.');
                        }
                    }} disabled={!newUnitName.trim()} className="flex-[2] bg-indigo-600 text-white p-4 rounded-2xl font-bold">Oluştur</button>
                </div>
            </div>
        </div>
      )}
    </div>
  );
};

export default Browse;
