const STORAGE_KEY = 'recall_minimal_data';
const USER_ID_KEY = 'recall_user_id';

export const getUserId = () => {
  let id = localStorage.getItem(USER_ID_KEY);
  if (!id) {
    id = 'user_' + Math.random().toString(36).substr(2, 9);
    localStorage.setItem(USER_ID_KEY, id);
  }
  return id;
};

export const setUserId = (id: string) => {
  localStorage.setItem(USER_ID_KEY, id);
  window.location.reload(); // Refresh to load new data
};

export const loadData = async () => {
  const userId = getUserId();
  
  let localData = { 
    subjects: [], 
    logs: [], 
    reviews: [], 
    progress: {}, 
    customCards: {},
    deletedCardIds: [],
    deletedUnits: {} // Lesson -> UnitNames[]
  };
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored) {
        const parsed = JSON.parse(stored);
        localData = { ...localData, ...parsed };
    }
  } catch (e) {
    console.error('Local load failed', e);
  }

  // Buluttan çek ama yereli bozma
  try {
    const response = await fetch(`/api/storage?userId=${userId}`);
    if (response.ok) {
      const cloudData = await response.json();
      if (cloudData && Object.keys(cloudData).length > 0) {
        // Merge strategy: If cloud has customCards and local doesn't, or vice-versa
        // For simplicity in this app, we'll use cloud if it's "more" than just defaults
        // But we MUST save it back to local to keep them in sync
        const merged = { ...localData, ...cloudData };
        localStorage.setItem(STORAGE_KEY, JSON.stringify(merged));
        return merged;
      }
    }
  } catch (e) {
    console.warn('Cloud load failed, using local data', e);
  }

  return localData;
};

export const saveData = async (data: any) => {
  const userId = getUserId();

  // Yerel her zaman hızlıca kaydedilir
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
  } catch (e) {
    console.error('Local save failed', e);
  }

  // Buluta senkronize et
  try {
    const res = await fetch(`/api/storage?userId=${userId}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });
    if (!res.ok) console.error('Cloud sync status error', res.status);
  } catch (e) {
    console.error('Cloud sync failed', e);
  }
};