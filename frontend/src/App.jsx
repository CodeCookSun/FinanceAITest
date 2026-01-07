import React, { useState } from 'react';
import axios from 'axios';

export default function App() {
  const [question, setQuestion] = useState('');
  const [answer, setAnswer] = useState('');
  const [loading, setLoading] = useState(false);

  const handleAsk = async () => {
    if (!question.trim()) return;
    setLoading(true);
    setAnswer('');
    try {
      const res = await axios.post('/api/ask', { question });
      setAnswer(res.data.answer);
    } catch (e) {
      setAnswer('出错啦，请重试');
    }
    setLoading(false);
  };

  return (
    <div style={{ padding: 24, maxWidth: 600, margin: '64px auto', fontFamily: 'sans-serif' }}>
      <h1>金融智能问答（RAG Demo）</h1>
      <div>
        <textarea
          rows={3}
          style={{ width: '100%', fontSize:16, padding: 12 }}
          placeholder="请输入你的金融问题，例如：什么是债券？"
          value={question}
          onChange={e => setQuestion(e.target.value)}
        />
      </div>
      <button style={{ marginTop: 18, padding: '8px 30px', fontSize: 18 }} onClick={handleAsk} disabled={loading}>
        {loading ? '提问中…' : '提问'}
      </button>
      {answer && (
        <div style={{ marginTop: 36, padding: 18, background: '#f6f8fa', borderRadius: 8 }}>
          <b>答案：</b>
          <div style={{ marginTop: 12, whiteSpace: 'pre-line' }}>{answer}</div>
        </div>
      )}
    </div>
  );
}
