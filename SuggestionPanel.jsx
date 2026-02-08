import React from 'react';

function SuggestionPanel({ citations }) {
  const invalidCitations = citations.filter(c => !c.valid);
  const validCitations = citations.filter(c => c.valid);

  return (
    <div className="suggestion-panel">
      <h3>💡 Citation Review</h3>
      
      <div className="summary">
        <p><strong>Total Citations Found:</strong> {citations.length}</p>
        <p><strong>Valid Citations:</strong> <span className="valid-count">{validCitations.length}</span></p>
        <p><strong>Citations Needing Review:</strong> <span className="invalid-count">{invalidCitations.length}</span></p>
      </div>

      {invalidCitations.length > 0 && (
        <div className="suggestions">
          <h4>Suggestions for Improvement:</h4>
          {invalidCitations.map((citation, index) => (
            <div key={index} className="suggestion-item">
              <p><strong>Citation:</strong> "{citation.text}"</p>
              <p><strong>Type:</strong> {citation.type}</p>
              {citation.suggestion && (
                <p><strong>Suggestion:</strong> {citation.suggestion}</p>
              )}
            </div>
          ))}
        </div>
      )}

      {validCitations.length > 0 && (
        <div className="valid-citations">
          <h4>✅ Valid Citations:</h4>
          <ul>
            {validCitations.map((citation, index) => (
              <li key={index}>{citation.text}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default SuggestionPanel;