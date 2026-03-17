import React, { useState, useEffect } from 'react';
import { X, HelpCircle, Share, PlusSquare, MoreVertical, Layers, Search, BookOpen, Settings } from 'lucide-react';

interface LayoutProps {
  children: React.ReactNode;
  currentView: string;
  setCurrentView: (view: string) => void;
}

const Layout: React.FC<LayoutProps> = ({ children, currentView, setCurrentView }) => {
  const [deferredPrompt, setDeferredPrompt] = useState<any>(null);
  const [isIOS, setIsIOS] = useState(false);
  const [showInstallHelp, setShowInstallHelp] = useState(false);
  const [isStandalone, setIsStandalone] = useState(false);

  useEffect(() => {
    const isIosDevice = /iPad|iPhone|iPod/.test(navigator.userAgent) && !(window as any).MSStream;
    setIsIOS(isIosDevice);

    if (window.matchMedia('(display-mode: standalone)').matches || (window.navigator as any).standalone === true) {
        setIsStandalone(true);
    }

    const handler = (e: any) => {
      e.preventDefault();
      setDeferredPrompt(e);
    };
    window.addEventListener('beforeinstallprompt', handler);
    return () => window.removeEventListener('beforeinstallprompt', handler);
  }, []);

  const handleInstallClick = async () => {
    if (!deferredPrompt) {
        setShowInstallHelp(true);
        return;
    }
    deferredPrompt.prompt();
    const { outcome } = await deferredPrompt.userChoice;
    if (outcome === 'accepted') {
      setDeferredPrompt(null);
    }
  };

  return (
    <div className="min-h-screen bg-[#f3f4f6] flex flex-col md:flex-row">
      {/* Sidebar for Desktop */}
      <aside className="hidden md:flex flex-col w-64 bg-white border-r border-gray-200 sticky top-0 h-screen p-6">
        <div className="flex items-center gap-3 mb-10 px-2">
            <div className="w-10 h-10 bg-indigo-600 rounded-xl flex items-center justify-center text-white shadow-lg shadow-indigo-100">
                <Layers className="w-6 h-6" />
            </div>
            <h1 className="text-2xl font-black text-gray-900 tracking-tight">RECALL</h1>
        </div>

        <nav className="flex-1 space-y-2">
            <button 
                onClick={() => setCurrentView('flashcards')}
                className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl font-bold transition-all ${currentView === 'flashcards' ? 'bg-indigo-50 text-indigo-600' : 'text-gray-500 hover:bg-gray-50'}`}
            >
                <BookOpen className="w-5 h-5" /> 
                Dersler
            </button>
            <button 
                onClick={() => setCurrentView('browse')}
                className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl font-bold transition-all ${currentView === 'browse' ? 'bg-indigo-50 text-indigo-600' : 'text-gray-500 hover:bg-gray-50'}`}
            >
                <Search className="w-5 h-5" />
                Göz At
            </button>
            <button 
                onClick={() => setCurrentView('settings')}
                className={`w-full flex items-center gap-3 px-4 py-3 rounded-xl font-bold transition-all ${currentView === 'settings' ? 'bg-indigo-50 text-indigo-600' : 'text-gray-500 hover:bg-gray-50'}`}
            >
                <Settings className="w-5 h-5" />
                Ayarlar
            </button>
        </nav>

        <div className="pt-6 border-t border-gray-100">
            <div className="bg-indigo-600 rounded-2xl p-4 text-white">
                <p className="text-xs font-bold opacity-80 uppercase tracking-widest mb-1">Versiyon</p>
                <p className="text-sm font-black">RECALL v2.0</p>
            </div>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 w-full max-w-7xl mx-auto pb-20 md:pb-0">
        {children}
      </main>

      {/* Mobile Bottom Navigation */}
      <nav className="md:hidden fixed bottom-0 inset-x-0 bg-white/80 backdrop-blur-xl border-t border-gray-100 flex items-center justify-around p-3 z-40 safe-area-bottom">
          <button 
              onClick={() => setCurrentView('flashcards')}
              className={`flex flex-col items-center gap-1 p-2 rounded-xl transition-all ${currentView === 'flashcards' ? 'text-indigo-600' : 'text-gray-400'}`}
          >
              <BookOpen className="w-6 h-6" />
              <span className="text-[10px] font-bold">Dersler</span>
          </button>
          <button 
              onClick={() => setCurrentView('browse')}
              className={`flex flex-col items-center gap-1 p-2 rounded-xl transition-all ${currentView === 'browse' ? 'text-indigo-600' : 'text-gray-400'}`}
          >
              <Search className="w-6 h-6" />
              <span className="text-[10px] font-bold">Göz At</span>
          </button>
          <button 
              onClick={() => setCurrentView('settings')}
              className={`flex flex-col items-center gap-1 p-2 rounded-xl transition-all ${currentView === 'settings' ? 'text-indigo-600' : 'text-gray-400'}`}
          >
              <Settings className="w-6 h-6" />
              <span className="text-[10px] font-bold">Ayarlar</span>
          </button>
      </nav>

      {showInstallHelp && (
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm z-[60] flex items-center justify-center p-4" onClick={() => setShowInstallHelp(false)}>
            <div className="bg-white rounded-2xl max-w-md w-full p-6 shadow-xl" onClick={e => e.stopPropagation()}>
                <div className="flex justify-between items-center mb-4 border-b border-gray-100 pb-4">
                    <h3 className="text-lg font-bold text-gray-800">Uygulama Nasıl Yüklenir?</h3>
                    <button onClick={() => setShowInstallHelp(false)} className="p-1 hover:bg-gray-100 rounded-full"><X className="w-5 h-5 text-gray-500"/></button>
                </div>
                
                <div className="space-y-6">
                    <div className={`p-4 rounded-xl border ${isIOS ? 'bg-blue-50 border-blue-200' : 'bg-gray-50 border-gray-200'}`}>
                        <div className="flex items-center gap-2 mb-3">
                            <span className="text-2xl">🍎</span>
                            <h4 className="font-bold text-gray-800">iPhone / iPad (Safari)</h4>
                        </div>
                        <ol className="list-decimal list-inside text-sm text-gray-600 space-y-2 ml-1">
                            <li><strong>Paylaş</strong> <Share className="w-4 h-4 inline mx-1"/> butonuna basın.</li>
                            <li><strong>"Ana Ekrana Ekle"</strong> <PlusSquare className="w-4 h-4 inline mx-1"/> seçeneğine tıklayın.</li>
                        </ol>
                    </div>

                    <div className={`p-4 rounded-xl border ${!isIOS ? 'bg-green-50 border-green-200' : 'bg-gray-50 border-gray-200'}`}>
                        <div className="flex items-center gap-2 mb-3">
                            <span className="text-2xl">🤖</span>
                            <h4 className="font-bold text-gray-800">Android (Chrome)</h4>
                        </div>
                         <ol className="list-decimal list-inside text-sm text-gray-600 space-y-2 ml-1">
                            <li>Üç nokta <MoreVertical className="w-4 h-4 inline mx-1"/> menüsüne basın.</li>
                            <li><strong>"Uygulamayı Yükle"</strong> seçeneğine tıklayın.</li>
                        </ol>
                    </div>
                </div>

                <button onClick={() => setShowInstallHelp(false)} className="w-full mt-6 bg-gray-100 hover:bg-gray-200 text-gray-700 font-medium py-3 rounded-xl">
                    Anladım
                </button>
            </div>
        </div>
      )}
    </div>
  );
};

export default Layout;