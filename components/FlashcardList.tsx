import React, { useState } from 'react';
import { flashcardData } from '../data';

interface FlashcardListProps {
  onStartStudy: (lesson: string, unit: string) => void;
  customCards?: any;
  deletedCardIds?: string[];
  deletedUnits?: any;
  selectedLesson: string | null;
  setSelectedLesson: (lesson: string | null) => void;
}

const FlashcardList: React.FC<FlashcardListProps> = ({ 
  onStartStudy, 
  customCards = {}, 
  deletedCardIds = [], 
  deletedUnits = {},
  selectedLesson,
  setSelectedLesson
}) => {

  const getCardCount = (lesson: string) => {
    let count = 0;
    const staticUnits = (flashcardData as any)[lesson] || {};
    const customUnits = customCards[lesson] || {};
    const deletedInLesson = deletedUnits[lesson] || [];
    
    const allUnitNames = new Set([...Object.keys(staticUnits), ...Object.keys(customUnits)]);
    
    allUnitNames.forEach(unit => {
      if (!deletedInLesson.includes(unit)) {
        count += getUnitCardCount(lesson, unit);
      }
    });
    return count;
  };

  const getUnitCardCount = (lesson: string, unit: string) => {
    const staticCards = (flashcardData as any)[lesson]?.[unit] || [];
    const customUnitCards = customCards[lesson]?.[unit] || [];
    
    const filteredStatic = staticCards.filter((c: any) => {
        const id = c.id || `${lesson}|${unit}|${c.question}`;
        return !deletedCardIds.includes(id);
    });
    
    return filteredStatic.length + customUnitCards.length;
  };

  const getAllUnits = (lesson: string) => {
    const staticUnits = (flashcardData as any)[lesson] || {};
    const customUnits = customCards[lesson] || {};
    const deletedInLesson = deletedUnits[lesson] || [];
    
    return Array.from(new Set([...Object.keys(staticUnits), ...Object.keys(customUnits)]))
      .filter(unit => !deletedInLesson.includes(unit));
  };

  return (
    <div className="max-w-2xl mx-auto pt-16 px-6 pb-24">
      {!selectedLesson ? (
        <div className="animate-in fade-in duration-500">
          <h1 className="text-4xl font-bold text-gray-900 mb-12">Ders Seçin</h1>
          <div className="space-y-4">
            {Object.keys(flashcardData).map(lesson => (
              <button
                key={lesson}
                onClick={() => setSelectedLesson(lesson)}
                className="w-full bg-white p-6 rounded-[24px] shadow-sm hover:shadow-md transition-all flex items-center justify-between group border border-gray-50"
              >
                <span className="text-xl font-bold text-gray-800">{lesson}</span>
                <span className="text-gray-400 font-medium">{getCardCount(lesson)} kart</span>
              </button>
            ))}
          </div>
        </div>
      ) : (
        <div className="animate-in fade-in duration-300">
          <div className="flex items-center justify-between mb-10">
            <h2 className="text-3xl font-bold text-gray-900">{selectedLesson}</h2>
            <button 
              onClick={() => setSelectedLesson(null)} 
              className="text-gray-400 hover:text-gray-700 font-medium text-sm px-4 py-2 hover:bg-gray-100 rounded-full transition-all"
            >
              Geri Dön
            </button>
          </div>
          <div className="space-y-3">
            {getAllUnits(selectedLesson).map(unit => (
              <button
                key={unit}
                onClick={() => onStartStudy(selectedLesson, unit)}
                className="w-full bg-white p-5 rounded-[20px] shadow-sm hover:shadow-md transition-all text-left flex items-center justify-between border border-gray-50 group"
              >
                <div>
                  <h4 className="font-bold text-gray-700 text-lg">{unit}</h4>
                  <p className="text-xs text-gray-400 mt-0.5">{getUnitCardCount(selectedLesson, unit)} Kart</p>
                </div>
                <div className="w-8 h-8 rounded-full bg-gray-50 flex items-center justify-center text-gray-400 group-hover:bg-indigo-50 group-hover:text-indigo-600 transition-colors text-sm">
                  →
                </div>
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default FlashcardList;
