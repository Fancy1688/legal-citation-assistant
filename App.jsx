import React, { useState } from 'react';
import './App.css';
import TextEditor from './components/TextEditor';
import CitationHighlighter from './components/CitationHighlighter';
import SuggestionPanel from './components/SuggestionPanel';

function App() {
  const [text, setText] = useState('');
  const [citations, setCitations] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleAnalyzeText = async (textContent) => {
    setText(textContent);
    setLoading(true);
    setError(null);

    try {
      const response = await fetch('http://localhost:8000/api/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: textContent }),
      });

      if (!response.ok) {
        throw new Error('Failed to analyze text');
      }

      const data = await response.json();
      setCitations(data.citations_found);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>⚖️ Legal Citation Assistant</h1>
        <p>Parse, validate, and improve legal citations using OSCOLA format</p>
      </header>

      <main className="App-main">
        <div className="container">
          <div className="editor-section">
            <TextEditor onAnalyze={handleAnalyzeText} />
          </div>

          <div className="results-section">
            {loading && <p className="loading">Analyzing citations...</p>}
            {error && <p className="error">Error: {error}</p>}

            {citations.length > 0 && (
              <>
                <CitationHighlighter text={text} citations={citations} />
                <SuggestionPanel citations={citations} />
              </>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;