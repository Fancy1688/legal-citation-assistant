import React, { useState } from 'react';

function TextEditor({ onAnalyze }) {
  const [textInput, setTextInput] = useState('');

  const handleAnalyzeClick = () => {
    if (textInput.trim()) {
      onAnalyze(textInput);
    }
  };

  const handleFileUpload = async (e) => {
    const file = e.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (event) => {
        setTextInput(event.target.result);
      };
      reader.readAsText(file);
    }
  };

  return (
    <div className="text-editor">
      <h2>📝 Text Editor</h2>
      
      <textarea
        value={textInput}
        onChange={(e) => setTextInput(e.target.value)}
        placeholder="Paste your legal document or text here... 
        
Example: The Constitution of the Republic of South Africa, 1996 protects fundamental rights. In Smith v Jones (2020) 1 SA 123, the court..."
        rows="15"
      />

      <div className="controls">
        <button onClick={handleAnalyzeClick} className="btn-primary">
          🔍 Analyze Citations
        </button>
        <label className="btn-secondary">
          📤 Upload Document
          <input type="file" onChange={handleFileUpload} accept=".txt,.pdf" />
        </label>
      </div>

      <div className="info">
        <p>✨ This tool recognizes South African legal citations in OSCOLA format</p>
      </div>
    </div>
  );
}

export default TextEditor;