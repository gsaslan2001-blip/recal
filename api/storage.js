import { kv } from '@vercel/kv';

export default async function handler(req, res) {
  const { method } = req;
  const { userId } = req.query;

  if (!userId) {
    return res.status(400).json({ error: 'userId is required' });
  }

  const key = `recall_user_${userId}`;

  if (method === 'GET') {
    try {
      const data = await kv.get(key);
      return res.status(200).json(data || { progress: {}, logs: [], reviews: [] });
    } catch (error) {
      return res.status(500).json({ error: error.message });
    }
  }

  if (method === 'POST') {
    try {
      const data = req.body;
      await kv.set(key, data);
      return res.status(200).json({ success: true });
    } catch (error) {
      return res.status(500).json({ error: error.message });
    }
  }

  return res.status(405).json({ error: 'Method not allowed' });
}
